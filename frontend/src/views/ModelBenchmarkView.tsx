import React, { useState, useEffect } from 'react';
import { Award, CheckCircle, LineChart as ChartIcon, BarChart2, ShieldCheck, Database } from 'lucide-react';
import { ResponsiveContainer, LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid } from 'recharts';
import { ModelLeaderboardEntry } from '../types';

export const ModelBenchmarkView: React.FC = () => {
  const [leaderboard, setLeaderboard] = useState<ModelLeaderboardEntry[]>([]);
  const [selectedModelName, setSelectedModelName] = useState<string>('ExtraTrees');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('/api/v1/models/leaderboard')
      .then(res => res.json())
      .then(data => {
        setLeaderboard(data || []);
        if (data.length > 0) setSelectedModelName(data[0].model_name);
        setLoading(false);
      })
      .catch(err => {
        console.error('Failed to load leaderboard:', err);
        setLoading(false);
      });
  }, []);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="neo-box p-6 flex items-center gap-3">
          <div className="animate-spin rounded-full h-6 w-6 border-b-2 border-emerald-600"></div>
          <span className="text-xs font-semibold text-slate-700">Loading Benchmark Suite...</span>
        </div>
      </div>
    );
  }

  const selectedModel = leaderboard.find(m => m.model_name === selectedModelName) || leaderboard[0];

  return (
    <div className="space-y-6">
      {/* Overview Card */}
      <div className="neo-box p-6">
        <h3 className="text-sm font-extrabold text-slate-800 tracking-tight">Model Leaderboard & Empirical Benchmark Suite</h3>
        <p className="text-xs text-slate-500 font-medium">Strict temporal out-of-time evaluation across candidate architectures (No faked metrics)</p>
      </div>

      {/* Leaderboard Table with Neomorphic Container */}
      <div className="neo-box overflow-hidden shadow-neo-md">
        <table className="w-full text-left text-xs border-collapse font-medium">
          <thead>
            <tr className="bg-[#e2e9f3] text-slate-600 border-b border-slate-300">
              <th className="py-3.5 px-4 uppercase text-[10px] font-bold">Architecture</th>
              <th className="py-3.5 px-4 uppercase text-[10px] font-bold">ROC-AUC</th>
              <th className="py-3.5 px-4 uppercase text-[10px] font-bold">PR-AUC</th>
              <th className="py-3.5 px-4 uppercase text-[10px] font-bold">Precision@5%</th>
              <th className="py-3.5 px-4 uppercase text-[10px] font-bold">Precision@10%</th>
              <th className="py-3.5 px-4 uppercase text-[10px] font-bold">Recall@10%</th>
              <th className="py-3.5 px-4 uppercase text-[10px] font-bold">Lift@10%</th>
              <th className="py-3.5 px-4 uppercase text-[10px] font-bold">Brier Score</th>
              <th className="py-3.5 px-4 uppercase text-[10px] font-bold">ECE (Calib)</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-200 font-mono">
            {leaderboard.map(m => {
              const isSelected = m.model_name === selectedModelName;
              return (
                <tr
                  key={m.model_name}
                  onClick={() => setSelectedModelName(m.model_name)}
                  className={`cursor-pointer transition-colors duration-200 ${
                    isSelected ? 'bg-emerald-50/70 font-bold' : 'hover:bg-slate-100/60'
                  }`}
                >
                  <td className="py-3.5 px-4 font-sans font-bold text-slate-800 flex items-center gap-2">
                    {isSelected && <span className="w-2 h-2 rounded-full bg-emerald-600 shadow-neo-sm"></span>}
                    {m.model_name}
                  </td>
                  <td className="py-3.5 px-4 text-emerald-700 font-black">{m.roc_auc.toFixed(4)}</td>
                  <td className="py-3.5 px-4 text-emerald-800 font-bold">{m.pr_auc.toFixed(4)}</td>
                  <td className="py-3.5 px-4 text-amber-800 font-bold">{(m.precision_at_5 * 100).toFixed(1)}%</td>
                  <td className="py-3.5 px-4 text-amber-800 font-black">{(m.precision_at_10 * 100).toFixed(1)}%</td>
                  <td className="py-3.5 px-4 text-sky-800 font-bold">{(m.recall_at_10 * 100).toFixed(1)}%</td>
                  <td className="py-3.5 px-4 text-emerald-800 font-black">{m.lift_at_10.toFixed(2)}x</td>
                  <td className="py-3.5 px-4 text-slate-600">{m.brier_score.toFixed(4)}</td>
                  <td className="py-3.5 px-4 text-slate-700 font-bold">{m.expected_calibration_error.toFixed(4)}</td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>

      {/* Selected Model Reliability & Capacity Curves */}
      {selectedModel && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {/* Reliability Calibration Curve */}
          <div className="neo-box p-6">
            <h4 className="text-sm font-extrabold text-slate-800 mb-1 tracking-tight">
              Reliability Calibration Curve ({selectedModel.model_name})
            </h4>
            <p className="text-xs text-slate-500 mb-4 font-medium">Empirical probability vs predicted confidence (Isotonic Calibrated)</p>
            <div className="h-56 neo-inset p-2 rounded-xl">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={selectedModel.reliability_curve}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#cbd5e1" />
                  <XAxis dataKey="mean_predicted_prob" tick={{ fill: '#64748b', fontSize: 10, fontWeight: 600 }} />
                  <YAxis domain={[0, 1]} tick={{ fill: '#64748b', fontSize: 10, fontWeight: 600 }} />
                  <Tooltip contentStyle={{ backgroundColor: '#ffffff', borderColor: '#cad5e5', fontSize: '11px', borderRadius: '10px', color: '#1e293b' }} />
                  <Line type="monotone" dataKey="fraction_of_positives" stroke="#059669" strokeWidth={2.5} name="Empirical Outcome" />
                </LineChart>
              </ResponsiveContainer>
            </div>
            <div className="text-center text-xs font-bold text-slate-600 mt-3">
              Expected Calibration Error (ECE): <span className="font-mono text-emerald-700 font-black">{selectedModel.expected_calibration_error.toFixed(4)}</span>
            </div>
          </div>

          {/* Intervention Capacity Curve */}
          <div className="neo-box p-6">
            <h4 className="text-sm font-extrabold text-slate-800 mb-1 tracking-tight">
              Intervention Reach Curve ({selectedModel.model_name})
            </h4>
            <p className="text-xs text-slate-500 mb-4 font-medium">Cumulative dropouts captured across intervention capacity sizes</p>
            <div className="h-56 neo-inset p-2 rounded-xl">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={selectedModel.capacity_curve}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#cbd5e1" />
                  <XAxis dataKey="capacity_percent" unit="%" tick={{ fill: '#64748b', fontSize: 10, fontWeight: 600 }} />
                  <YAxis domain={[0, 1]} tick={{ fill: '#64748b', fontSize: 10, fontWeight: 600 }} />
                  <Tooltip contentStyle={{ backgroundColor: '#ffffff', borderColor: '#cad5e5', fontSize: '11px', borderRadius: '10px', color: '#1e293b' }} />
                  <Line type="monotone" dataKey="recall" stroke="#0284c7" strokeWidth={2.5} name="Dropout Recall" />
                  <Line type="monotone" dataKey="precision" stroke="#d97706" strokeWidth={2.5} name="Intervention Precision" />
                </LineChart>
              </ResponsiveContainer>
            </div>
            <div className="flex items-center justify-center gap-6 mt-3 text-xs font-bold text-slate-600">
              <span className="flex items-center gap-1.5"><span className="w-2.5 h-1 bg-sky-600 rounded-full"></span> Recall</span>
              <span className="flex items-center gap-1.5"><span className="w-2.5 h-1 bg-amber-600 rounded-full"></span> Precision</span>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
