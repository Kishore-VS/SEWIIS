import React, { useState, useEffect } from 'react';
import { School as SchoolIcon, Users, AlertTriangle, Clock, MapPin } from 'lucide-react';
import { SchoolSummary } from '../types';

export const SchoolsView: React.FC<{ onFilterBySchool: (schoolId: string) => void }> = ({ onFilterBySchool }) => {
  const [schools, setSchools] = useState<SchoolSummary[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('/api/v1/schools')
      .then(res => res.json())
      .then(data => {
        setSchools(data || []);
        setLoading(false);
      })
      .catch(err => {
        console.error('Failed to load schools:', err);
        setLoading(false);
      });
  }, []);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="neo-box p-6 flex items-center gap-3">
          <div className="animate-spin rounded-full h-6 w-6 border-b-2 border-emerald-600"></div>
          <span className="text-xs font-semibold text-slate-700">Loading Schools Context...</span>
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="neo-box p-6">
        <h3 className="text-sm font-extrabold text-slate-800 tracking-tight">District Schools & Hierarchical Context</h3>
        <p className="text-xs text-slate-500 font-medium">Institutional indicators, resource indices, and aggregated student risk profiles</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-5">
        {schools.map(sch => (
          <div 
            key={sch.school_id}
            onClick={() => onFilterBySchool(sch.school_id)}
            className="neo-box p-5 hover:scale-[1.015] transition-all duration-300 cursor-pointer flex flex-col justify-between"
          >
            <div>
              <div className="flex items-center justify-between mb-3">
                <span className="neo-pill px-2.5 py-0.5 text-xs font-bold font-mono text-emerald-800 bg-emerald-50 border border-emerald-300">
                  {sch.school_id}
                </span>
                <span className="text-[11px] text-slate-500 font-medium flex items-center gap-1">
                  <MapPin className="w-3 h-3 text-slate-400" />
                  {sch.region}
                </span>
              </div>
              <h4 className="font-extrabold text-sm text-slate-800 mb-1 tracking-tight">{sch.name}</h4>
              <p className="text-xs text-slate-500 font-medium mb-4">{sch.urban_rural} • {sch.student_count} Enrolled</p>

              <div className="grid grid-cols-2 gap-2.5 mb-4">
                <div className="neo-inset p-2.5">
                  <div className="text-[10px] text-slate-500 font-semibold">Elevated Risk</div>
                  <div className="text-base font-bold text-amber-700 font-mono mt-0.5">{sch.elevated_risk_count}</div>
                </div>
                <div className="neo-inset p-2.5">
                  <div className="text-[10px] text-slate-500 font-semibold">Urgent Cases</div>
                  <div className="text-base font-bold text-rose-700 font-mono mt-0.5">{sch.urgent_count}</div>
                </div>
              </div>
            </div>

            <div className="pt-3 border-t border-slate-200 space-y-1.5 text-xs text-slate-600 font-medium">
              <div className="flex items-center justify-between">
                <span>Avg Attendance:</span>
                <span className="font-mono text-slate-800 font-bold">{(sch.avg_attendance * 100).toFixed(1)}%</span>
              </div>
              <div className="flex items-center justify-between">
                <span>Resource Index:</span>
                <span className="font-mono text-emerald-700 font-bold">{sch.resource_index.toFixed(2)}</span>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
