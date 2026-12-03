import React, { useState, useEffect } from 'react';
import { 
  X, 
  User, 
  ShieldAlert, 
  ShieldCheck, 
  Sparkles, 
  Sliders,
  ArrowRight
} from 'lucide-react';
import { 
  ResponsiveContainer, 
  LineChart, 
  Line, 
  XAxis, 
  YAxis, 
  Tooltip, 
  CartesianGrid 
} from 'recharts';
import { StudentSummary } from '../types';
import { RiskBadge } from '../components/RiskBadge';
import { UrgencyBadge } from '../components/UrgencyBadge';

interface ModalProps {
  studentId: string;
  onClose: () => void;
}

export const StudentProfileModal: React.FC<ModalProps> = ({ studentId, onClose }) => {
  const [data, setData] = useState<{ profile: StudentSummary; historical_timeline: any[] } | null>(null);
  const [loading, setLoading] = useState(true);

  // Counterfactual Simulator State
  const [targetAttendance, setTargetAttendance] = useState<number>(0.90);
  const [targetGpa, setTargetGpa] = useState<number>(75.0);
  const [cfResult, setCfResult] = useState<any>(null);
  const [simulating, setSimulating] = useState(false);

  useEffect(() => {
    fetch(`/api/v1/students/${studentId}`)
      .then(res => res.json())
      .then(resData => {
        setData(resData);
        setTargetAttendance(Math.min(0.95, (resData.profile.attendance_rate_current || 0.8) + 0.10));
        setTargetGpa(Math.min(90.0, (resData.profile.gpa_current || 65) + 10.0));
        setLoading(false);
      })
      .catch(err => {
        console.error('Failed to load student profile:', err);
        setLoading(false);
      });
  }, [studentId]);

  const handleSimulate = () => {
    if (!data) return;
    setSimulating(true);
    fetch(`/api/v1/students/${studentId}/counterfactual`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        target_attendance_rate: targetAttendance,
        target_gpa: targetGpa
      })
    })
      .then(res => res.json())
      .then(resData => {
        setCfResult(resData);
        setSimulating(false);
      })
      .catch(err => {
        console.error('Simulation failed:', err);
        setSimulating(false);
      });
  };

  if (loading || !data) {
    return (
      <div className="fixed inset-0 bg-slate-900/40 backdrop-blur-sm z-50 flex items-center justify-center p-4">
        <div className="neo-box p-8 max-w-sm w-full text-center">
          <div className="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-emerald-600 mb-3"></div>
          <p className="text-xs font-bold text-slate-700">Retrieving Student 360 Profile...</p>
        </div>
      </div>
    );
  }

  const { profile, historical_timeline } = data;

  const timelineChartData = historical_timeline.map((h, i) => ({
    label: `Y${h.school_year % 100} T${h.term || 1}`,
    gpa: h.grade_numeric,
    attendance: (h.attendance_rate || 0.9) * 100
  }));

  return (
    <div className="fixed inset-0 bg-slate-900/50 backdrop-blur-sm z-50 flex items-center justify-center p-4 overflow-y-auto">
      <div className="neo-box max-w-4xl w-full max-h-[90vh] flex flex-col shadow-neo-lg overflow-hidden my-auto border border-white">
        {/* Header */}
        <div className="px-6 py-4 bg-[#e2e9f3] border-b border-slate-300 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl neo-box flex items-center justify-center text-emerald-700">
              <User className="w-5 h-5" />
            </div>
            <div>
              <div className="flex items-center gap-2">
                <h3 className="font-extrabold text-base text-slate-800 font-mono">{profile.student_id}</h3>
                <RiskBadge band={profile.risk_band} score={profile.predicted_risk} />
                <UrgencyBadge band={profile.urgency_band} />
              </div>
              <p className="text-xs text-slate-600 font-medium mt-0.5">
                School: <span className="text-slate-900 font-bold">{profile.school_id}</span> | Gender: {profile.gender} | SES: {profile.socioeconomic_status}
              </p>
            </div>
          </div>
          <button onClick={onClose} className="neo-btn p-2 text-slate-500 hover:text-slate-800">
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Body */}
        <div className="p-6 space-y-6 overflow-y-auto bg-[#ebf0f7]">
          {/* Explanation Banner */}
          <div className="neo-box-subtle p-4 border border-emerald-300 bg-emerald-50/40">
            <div className="flex items-start gap-3">
              <Sparkles className="w-5 h-5 text-emerald-700 shrink-0 mt-0.5" />
              <div>
                <h4 className="text-xs font-extrabold text-emerald-900 uppercase tracking-wider mb-1">
                  Model Explanation & Decision Context
                </h4>
                <p className="text-xs text-slate-700 leading-relaxed font-medium">
                  {profile.explanation_text}
                </p>
              </div>
            </div>
          </div>

          {/* Longitudinal Trajectory Chart */}
          <div className="neo-box-subtle p-4">
            <h4 className="text-xs font-extrabold text-slate-800 uppercase tracking-wider mb-3">
              Historical Academic & Attendance Trajectory
            </h4>
            <div className="h-44 neo-inset p-2 rounded-xl">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={timelineChartData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#cbd5e1" />
                  <XAxis dataKey="label" tick={{ fill: '#64748b', fontSize: 10, fontWeight: 600 }} />
                  <YAxis domain={[0, 100]} tick={{ fill: '#64748b', fontSize: 10, fontWeight: 600 }} />
                  <Tooltip contentStyle={{ backgroundColor: '#ffffff', borderColor: '#cad5e5', fontSize: '11px', borderRadius: '10px', color: '#1e293b' }} />
                  <Line type="monotone" dataKey="gpa" stroke="#0284c7" strokeWidth={2.5} name="GPA Score (0-100)" />
                  <Line type="monotone" dataKey="attendance" stroke="#059669" strokeWidth={2.5} name="Attendance Rate %" />
                </LineChart>
              </ResponsiveContainer>
            </div>
            <div className="flex items-center justify-center gap-6 mt-3 text-[11px] font-bold text-slate-600">
              <span className="flex items-center gap-1.5"><span className="w-2.5 h-1 bg-sky-600 rounded-full"></span> GPA Score</span>
              <span className="flex items-center gap-1.5"><span className="w-2.5 h-1 bg-emerald-600 rounded-full"></span> Attendance Rate %</span>
            </div>
          </div>

          {/* Dual-Direction SHAP: Risk Drivers vs Protective Factors */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {/* Risk Drivers */}
            <div className="neo-box-subtle p-4 border border-rose-300 bg-rose-50/30">
              <div className="flex items-center gap-2 mb-3">
                <ShieldAlert className="w-4 h-4 text-rose-700" />
                <h4 className="text-xs font-extrabold text-rose-900 uppercase tracking-wider">Top Risk Drivers (+)</h4>
              </div>
              <div className="space-y-3">
                {profile.top_risk_factors.length === 0 ? (
                  <p className="text-xs text-slate-500">No elevated risk factors detected.</p>
                ) : (
                  profile.top_risk_factors.map((rf, idx) => (
                    <div key={idx} className="neo-inset p-2.5 space-y-1">
                      <div className="flex items-center justify-between text-xs font-bold">
                        <span className="text-slate-800">{rf.display_name}</span>
                        <span className="text-rose-700 font-mono text-[11px]">+{rf.attribution_weight.toFixed(3)}</span>
                      </div>
                      <p className="text-[11px] text-slate-600 font-medium">{rf.summary}</p>
                    </div>
                  ))
                )}
              </div>
            </div>

            {/* Protective Factors */}
            <div className="neo-box-subtle p-4 border border-emerald-300 bg-emerald-50/30">
              <div className="flex items-center gap-2 mb-3">
                <ShieldCheck className="w-4 h-4 text-emerald-700" />
                <h4 className="text-xs font-extrabold text-emerald-900 uppercase tracking-wider">Top Protective Buffers (-)</h4>
              </div>
              <div className="space-y-3">
                {profile.top_protective_factors.length === 0 ? (
                  <p className="text-xs text-slate-500">No major protective buffers identified.</p>
                ) : (
                  profile.top_protective_factors.map((pf, idx) => (
                    <div key={idx} className="neo-inset p-2.5 space-y-1">
                      <div className="flex items-center justify-between text-xs font-bold">
                        <span className="text-slate-800">{pf.display_name}</span>
                        <span className="text-emerald-700 font-mono text-[11px]">{pf.attribution_weight.toFixed(3)}</span>
                      </div>
                      <p className="text-[11px] text-slate-600 font-medium">{pf.summary}</p>
                    </div>
                  ))
                )}
              </div>
            </div>
          </div>

          {/* Interactive Live "What-If" Counterfactual Simulator */}
          <div className="neo-box p-5 border border-emerald-400 bg-emerald-50/30">
            <div className="flex items-center justify-between mb-4">
              <div className="flex items-center gap-2">
                <Sliders className="w-4 h-4 text-emerald-700" />
                <h4 className="text-xs font-extrabold text-emerald-950 uppercase tracking-wider">
                  Interactive Counterfactual Simulator ("What-If")
                </h4>
              </div>
              <span className="text-[10px] text-slate-600 font-mono font-bold">Model-Based Projection</span>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-5 mb-5">
              <div>
                <div className="flex items-center justify-between text-xs font-semibold text-slate-700 mb-1.5">
                  <span>Target Attendance Rate:</span>
                  <span className="font-mono text-emerald-700 font-black">{(targetAttendance * 100).toFixed(0)}%</span>
                </div>
                <input
                  type="range"
                  min="0.50"
                  max="1.00"
                  step="0.01"
                  value={targetAttendance}
                  onChange={(e) => setTargetAttendance(parseFloat(e.target.value))}
                  className="w-full"
                />
              </div>

              <div>
                <div className="flex items-center justify-between text-xs font-semibold text-slate-700 mb-1.5">
                  <span>Target Academic GPA:</span>
                  <span className="font-mono text-sky-700 font-black">{targetGpa.toFixed(0)}</span>
                </div>
                <input
                  type="range"
                  min="40.0"
                  max="100.0"
                  step="1.0"
                  value={targetGpa}
                  onChange={(e) => setTargetGpa(parseFloat(e.target.value))}
                  className="w-full"
                />
              </div>
            </div>

            <div className="flex items-center justify-between pt-3 border-t border-slate-300">
              <button
                onClick={handleSimulate}
                disabled={simulating}
                className="neo-btn px-4 py-2.5 text-white bg-emerald-700 hover:bg-emerald-800 rounded-xl text-xs font-bold transition-all flex items-center gap-1.5 shadow-neo-sm"
              >
                {simulating ? 'Simulating...' : 'Simulate Intervention Impact'}
                <ArrowRight className="w-3.5 h-3.5" />
              </button>

              {cfResult && (
                <div className="flex items-center gap-3 text-xs">
                  <span className="text-slate-600 font-medium">Projected Risk:</span>
                  <span className="font-black text-slate-900 font-mono text-sm">{(cfResult.projected_risk * 100).toFixed(1)}%</span>
                  <span className="neo-pill px-3 py-1 bg-emerald-100 text-emerald-800 font-mono font-bold text-xs border border-emerald-300">
                    -{(cfResult.risk_reduction * 100).toFixed(1)}% Risk Reduction
                  </span>
                </div>
              )}
            </div>
          </div>

          {/* Recommended Interventions */}
          <div className="space-y-3">
            <h4 className="text-xs font-extrabold text-slate-800 uppercase tracking-wider">
              Recommended Intervention Programs
            </h4>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              {profile.recommendations.map((rec, idx) => (
                <div key={idx} className="neo-box-subtle p-4 flex flex-col justify-between">
                  <div>
                    <div className="flex items-center justify-between mb-1">
                      <span className="text-xs font-bold text-emerald-800">{rec.title}</span>
                      <span className="text-[11px] font-mono text-slate-600 font-bold">${rec.estimated_cost}</span>
                    </div>
                    <p className="text-[11px] text-slate-600 font-medium mb-2">{rec.description}</p>
                  </div>
                  <div className="pt-2 border-t border-slate-200 flex items-center justify-between text-[11px] font-semibold">
                    <span className="text-slate-500">Eligibility Match:</span>
                    <span className="font-mono text-emerald-700 font-bold">{(rec.match_score * 100).toFixed(0)}%</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
