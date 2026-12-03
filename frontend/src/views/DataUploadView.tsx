import React, { useState, useEffect, useCallback } from 'react';
import { Upload, FileUp, CheckCircle2, XCircle, Trash2, FileSpreadsheet, AlertTriangle, Database, Clock, Columns, Rows3 } from 'lucide-react';

interface UploadPreview {
  filename: string;
  rows: number;
  columns: number;
  size_bytes: number;
  column_names: string[];
  dtypes: Record<string, string>;
  sample_rows: Record<string, any>[];
  missing_summary: Record<string, number>;
  status: string;
  message: string;
}

interface UploadRecord {
  filename: string;
  original_name: string;
  uploaded_at: string;
  rows: number;
  columns: number;
  size_bytes: number;
  column_names: string[];
  status: string;
}

function formatBytes(bytes: number): string {
  if (bytes === 0) return '0 B';
  const k = 1024;
  const sizes = ['B', 'KB', 'MB', 'GB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return parseFloat((bytes / Math.pow(k, i)).toFixed(1)) + ' ' + sizes[i];
}

function formatDate(iso: string): string {
  const d = new Date(iso);
  return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric', hour: '2-digit', minute: '2-digit' });
}

export const DataUploadView: React.FC = () => {
  const [dragging, setDragging] = useState(false);
  const [uploading, setUploading] = useState(false);
  const [preview, setPreview] = useState<UploadPreview | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [history, setHistory] = useState<UploadRecord[]>([]);
  const [loadingHistory, setLoadingHistory] = useState(true);

  const fetchHistory = useCallback(async () => {
    try {
      const res = await fetch('/api/v1/data/history');
      if (res.ok) {
        const data = await res.json();
        setHistory(data.uploads || []);
      }
    } catch (e) {
      console.error('Failed to load upload history:', e);
    } finally {
      setLoadingHistory(false);
    }
  }, []);

  useEffect(() => { fetchHistory(); }, [fetchHistory]);

  const handleUpload = async (file: File) => {
    setUploading(true);
    setError(null);
    setPreview(null);

    const formData = new FormData();
    formData.append('file', file);

    try {
      const res = await fetch('/api/v1/data/upload', {
        method: 'POST',
        body: formData,
      });

      if (!res.ok) {
        const errData = await res.json().catch(() => ({ detail: 'Upload failed' }));
        throw new Error(errData.detail || `HTTP ${res.status}`);
      }

      const data: UploadPreview = await res.json();
      setPreview(data);
      fetchHistory();
    } catch (e: any) {
      setError(e.message || 'Upload failed');
    } finally {
      setUploading(false);
    }
  };

  const handleDelete = async (filename: string) => {
    try {
      const res = await fetch(`/api/v1/data/uploads/${filename}`, { method: 'DELETE' });
      if (res.ok) {
        setHistory(prev => prev.filter(r => r.filename !== filename));
        if (preview?.filename === filename) setPreview(null);
      }
    } catch (e) {
      console.error('Delete failed:', e);
    }
  };

  const onDragOver = (e: React.DragEvent) => { e.preventDefault(); setDragging(true); };
  const onDragLeave = () => setDragging(false);
  const onDrop = (e: React.DragEvent) => {
    e.preventDefault();
    setDragging(false);
    const file = e.dataTransfer.files[0];
    if (file) handleUpload(file);
  };

  const onFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) handleUpload(file);
    e.target.value = '';
  };

  const missingCount = preview ? Object.keys(preview.missing_summary).length : 0;

  return (
    <div className="space-y-6">
      {/* Upload Zone */}
      <div
        className={`neo-box p-8 transition-all duration-300 cursor-pointer group ${
          dragging
            ? 'border-2 border-emerald-400 bg-emerald-50/30 shadow-[inset_0_0_30px_rgba(16,185,129,0.08)]'
            : 'border border-transparent hover:border-emerald-300/50'
        }`}
        onDragOver={onDragOver}
        onDragLeave={onDragLeave}
        onDrop={onDrop}
        onClick={() => document.getElementById('file-input')?.click()}
      >
        <input
          id="file-input"
          type="file"
          accept=".csv,.parquet,.xlsx,.xls"
          className="hidden"
          onChange={onFileSelect}
        />

        <div className="flex flex-col items-center justify-center text-center py-6">
          <div className={`w-16 h-16 rounded-2xl flex items-center justify-center mb-5 transition-all duration-300 ${
            dragging
              ? 'bg-emerald-100 text-emerald-600 scale-110'
              : uploading
                ? 'neo-inset text-emerald-600'
                : 'neo-box-subtle text-slate-400 group-hover:text-emerald-500 group-hover:scale-105'
          }`}>
            {uploading ? (
              <div className="animate-spin rounded-full h-7 w-7 border-b-2 border-emerald-600" />
            ) : (
              <FileUp className="w-7 h-7" />
            )}
          </div>

          <h3 className="text-sm font-extrabold text-slate-800 tracking-tight mb-1.5">
            {uploading ? 'Uploading & Validating...' : dragging ? 'Drop file here' : 'Upload Student Dataset'}
          </h3>
          <p className="text-xs text-slate-500 font-medium max-w-md">
            Drag and drop a <span className="font-bold text-slate-600">CSV</span>, <span className="font-bold text-slate-600">Parquet</span>, or <span className="font-bold text-slate-600">Excel</span> file, or click to browse.
            The system will validate the schema and display a preview.
          </p>

          {!uploading && (
            <button
              className="neo-btn px-5 py-2.5 mt-5 text-xs font-bold text-emerald-700 flex items-center gap-2 hover:text-emerald-800"
              onClick={(e) => { e.stopPropagation(); document.getElementById('file-input')?.click(); }}
            >
              <Upload className="w-3.5 h-3.5" />
              Browse Files
            </button>
          )}
        </div>
      </div>

      {/* Error State */}
      {error && (
        <div className="neo-box p-5 border border-red-300 bg-red-50/40">
          <div className="flex items-center gap-3">
            <div className="w-9 h-9 rounded-xl bg-red-100 flex items-center justify-center shrink-0">
              <XCircle className="w-5 h-5 text-red-600" />
            </div>
            <div>
              <h4 className="text-xs font-black text-red-800 uppercase tracking-wider">Upload Failed</h4>
              <p className="text-xs text-red-700 font-medium mt-0.5">{error}</p>
            </div>
          </div>
        </div>
      )}

      {/* Upload Preview */}
      {preview && (
        <div className="space-y-5 animate-in">
          {/* Success Banner */}
          <div className="neo-box p-5 border border-emerald-300 bg-emerald-50/30">
            <div className="flex items-center gap-3">
              <div className="w-9 h-9 rounded-xl bg-emerald-100 flex items-center justify-center shrink-0">
                <CheckCircle2 className="w-5 h-5 text-emerald-600" />
              </div>
              <div className="flex-1 min-w-0">
                <h4 className="text-xs font-black text-emerald-800 uppercase tracking-wider">Upload Successful</h4>
                <p className="text-xs text-emerald-700 font-medium mt-0.5 truncate">{preview.message}</p>
              </div>
            </div>
          </div>

          {/* Dataset Stats */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {[
              { label: 'Total Rows', value: preview.rows.toLocaleString(), icon: Rows3, color: 'text-sky-700' },
              { label: 'Columns', value: preview.columns.toString(), icon: Columns, color: 'text-indigo-700' },
              { label: 'File Size', value: formatBytes(preview.size_bytes), icon: Database, color: 'text-violet-700' },
              { label: 'Missing Fields', value: missingCount > 0 ? `${missingCount} cols` : 'None', icon: missingCount > 0 ? AlertTriangle : CheckCircle2, color: missingCount > 0 ? 'text-amber-700' : 'text-emerald-700' },
            ].map((stat) => (
              <div key={stat.label} className="neo-inset p-4">
                <div className="flex items-center gap-2 mb-1.5">
                  <stat.icon className={`w-3.5 h-3.5 ${stat.color}`} />
                  <span className="text-[10px] font-semibold text-slate-500 uppercase tracking-wider">{stat.label}</span>
                </div>
                <span className={`text-lg font-black font-mono ${stat.color}`}>{stat.value}</span>
              </div>
            ))}
          </div>

          {/* Column Schema */}
          <div className="neo-box p-5">
            <h4 className="text-xs font-black text-slate-800 uppercase tracking-wider mb-4 flex items-center gap-2">
              <Columns className="w-4 h-4 text-indigo-600" />
              Detected Schema ({preview.column_names.length} columns)
            </h4>
            <div className="flex flex-wrap gap-2">
              {preview.column_names.map((col) => (
                <div key={col} className="neo-pill px-3 py-1.5 text-[10px] font-mono font-bold text-slate-700 flex items-center gap-1.5 border border-white/60">
                  <span className={`w-1.5 h-1.5 rounded-full ${
                    preview.missing_summary[col] ? 'bg-amber-400' : 'bg-emerald-400'
                  }`} />
                  <span>{col}</span>
                  <span className="text-slate-400 font-normal ml-0.5">({preview.dtypes[col]})</span>
                </div>
              ))}
            </div>
          </div>

          {/* Missing Values Detail */}
          {missingCount > 0 && (
            <div className="neo-box p-5 border border-amber-200 bg-amber-50/20">
              <h4 className="text-xs font-black text-amber-800 uppercase tracking-wider mb-3 flex items-center gap-2">
                <AlertTriangle className="w-4 h-4 text-amber-600" />
                Missing Value Summary
              </h4>
              <div className="grid grid-cols-2 md:grid-cols-4 gap-2">
                {Object.entries(preview.missing_summary).map(([col, count]) => (
                  <div key={col} className="neo-box-subtle p-2.5 bg-white/60">
                    <span className="text-[10px] font-mono font-bold text-slate-600 block truncate">{col}</span>
                    <span className="text-xs font-black text-amber-700">{count.toLocaleString()} missing</span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Sample Data Table */}
          {preview.sample_rows.length > 0 && (
            <div className="neo-box p-5">
              <h4 className="text-xs font-black text-slate-800 uppercase tracking-wider mb-4 flex items-center gap-2">
                <FileSpreadsheet className="w-4 h-4 text-sky-600" />
                Data Preview (First {preview.sample_rows.length} rows)
              </h4>
              <div className="overflow-x-auto rounded-xl neo-inset">
                <table className="w-full text-left text-[11px] border-collapse font-mono">
                  <thead>
                    <tr className="bg-[#e2e9f3] text-slate-600">
                      {preview.column_names.slice(0, 12).map((col) => (
                        <th key={col} className="py-2.5 px-3 font-sans font-bold uppercase text-[9px] tracking-wider whitespace-nowrap border-b border-slate-300">
                          {col}
                        </th>
                      ))}
                      {preview.column_names.length > 12 && (
                        <th className="py-2.5 px-3 font-sans font-bold text-[9px] text-slate-400 border-b border-slate-300">
                          +{preview.column_names.length - 12} more
                        </th>
                      )}
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-200">
                    {preview.sample_rows.map((row, idx) => (
                      <tr key={idx} className="hover:bg-[#e4ebf5] transition-colors">
                        {preview.column_names.slice(0, 12).map((col) => (
                          <td key={col} className="py-2 px-3 text-slate-700 whitespace-nowrap max-w-[160px] truncate">
                            {row[col] !== null && row[col] !== undefined ? String(row[col]) : (
                              <span className="text-amber-400 italic font-sans text-[9px]">null</span>
                            )}
                          </td>
                        ))}
                        {preview.column_names.length > 12 && (
                          <td className="py-2 px-3 text-slate-400">…</td>
                        )}
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}
        </div>
      )}

      {/* Upload History */}
      <div className="neo-box p-6">
        <div className="flex items-center justify-between mb-5">
          <h4 className="text-sm font-extrabold text-slate-800 tracking-tight flex items-center gap-2">
            <Clock className="w-4 h-4 text-slate-500" />
            Upload History
          </h4>
          <span className="neo-pill px-3 py-1 text-[10px] font-mono font-bold text-slate-600 border border-white/60">
            {history.length} files
          </span>
        </div>

        {loadingHistory ? (
          <div className="flex items-center justify-center py-10">
            <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-emerald-600" />
          </div>
        ) : history.length === 0 ? (
          <div className="text-center py-10">
            <Database className="w-10 h-10 text-slate-300 mx-auto mb-3" />
            <p className="text-xs text-slate-500 font-medium">No datasets uploaded yet.</p>
            <p className="text-[10px] text-slate-400 mt-1">Upload a CSV or Parquet file to get started.</p>
          </div>
        ) : (
          <div className="space-y-3">
            {history.map((record) => (
              <div key={record.filename} className="neo-box-subtle p-4 flex items-center gap-4 bg-white/50 group hover:shadow-sm transition-shadow">
                <div className="w-10 h-10 rounded-xl neo-box flex items-center justify-center shrink-0">
                  <FileSpreadsheet className="w-5 h-5 text-emerald-600" />
                </div>
                <div className="flex-1 min-w-0">
                  <h5 className="text-xs font-bold text-slate-800 truncate">{record.original_name}</h5>
                  <div className="flex items-center gap-3 mt-1 text-[10px] text-slate-500 font-medium">
                    <span>{record.rows.toLocaleString()} rows</span>
                    <span className="w-1 h-1 rounded-full bg-slate-300" />
                    <span>{record.columns} cols</span>
                    <span className="w-1 h-1 rounded-full bg-slate-300" />
                    <span>{formatBytes(record.size_bytes)}</span>
                    <span className="w-1 h-1 rounded-full bg-slate-300" />
                    <span>{formatDate(record.uploaded_at)}</span>
                  </div>
                </div>
                <span className="neo-pill px-2 py-0.5 text-[9px] font-bold uppercase tracking-wider text-emerald-700 border border-emerald-300 bg-emerald-50">
                  {record.status}
                </span>
                <button
                  onClick={() => handleDelete(record.filename)}
                  className="neo-btn p-2 text-slate-400 hover:text-red-500 opacity-0 group-hover:opacity-100 transition-all"
                  title="Delete upload"
                >
                  <Trash2 className="w-4 h-4" />
                </button>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};
