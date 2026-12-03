import React, { useEffect, useState } from 'react';
import { 
  Users, 
  AlertTriangle, 
  Clock, 
  Award,
  ArrowUpRight,
  Sparkles,
  TrendingUp
} from 'lucide-react';
import { 
  ResponsiveContainer, 
  AreaChart, 
  Area, 
  XAxis, 
  YAxis, 
  Tooltip, 
  PieChart,
  Pie,
  Cell
} from 'recharts';
import { DistrictSummary, ModelLeaderboardEntry } from '../types';

export const ExecutiveOverview: React.FC<{ onNavigateToStudents: () => void }> = ({ onNavigateToStudents }) => {
  const [summary, setSummary] = useState<DistrictSummary | null>(null);
  const [leaderboard, setLeaderboard] = useState<ModelLeaderboardEntry[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([
      fetch('/api/v1/dashboard/summary').then(res => res.json()),
      fetch('/api/v1/models/leaderboard').then(res => res.json())
    ])
      .then(([sumData, lbData]) => {
        setSummary(sumData);
        setLeaderboard(lbData);
        setLoading(false);
      })
      .catch(err => {
        console.error('Failed to fetch dashboard data:', err);
        setLoading(false);
      });
  }, []);

  if (loading || !summary) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="neo-box p-6 flex items-center gap-3">
          <div className="animate-spin rounded-full h-6 w-6 border-b-2 border-emerald-600"></div>
          <span className="text-xs font-semibold text-slate-700">Loading Intelligence Suite...</span>
        </div>
      </div>
    );
  }

  const championModel = leaderboard.find(m => m.model_name === summary.champion_model_name) || leaderboard[0];
  const capacityData = championModel?.capacity_curve || [];

  const riskPieData = [
    { name: 'On Track (Low)', value: summary.risk_distribution.LOW || 0, color: '#059669' },
    { name: 'Moderate', value: summary.risk_distribution.MODERATE || 0, color: '#d97706' },
    { name: 'Elevated Risk', value: summary.risk_distribution.HIGH || 0, color: '#e11d48' },
    { name: 'Critical Risk', value: summary.risk_distribution.CRITICAL || 0, color: '#991b1b' },
  ];

  return (
    <div className="space-y-7">
      {/* 5-Question Framework Neomorphic Banner */}
      <div className="neo-box p-6 border border-emerald-300/50 shadow-neo-md relative overflow-hidden bg-gradient-to-r from-[#ebf0f7] via-[#eef4fb] to-[#ecfdf5]">
        <div className="flex items-center gap-3 mb-2.5">
          <div className="w-8 h-8 rounded-lg bg-emerald-100 border border-emerald-300 flex items-center justify-center text-emerald-700 shadow-neo-sm">
            <Sparkles className="w-4 h-4" />
          </div>
          <h3 className="text-sm font-extrabold text-slate-800 tracking-tight">5-Question Decision Intelligence Engine Active</h3>
        </div>
        <p className="text-xs text-slate-600 leading-relaxed font-medium">
          <span className="text-emerald-700 font-bold">1. WHO</span> is at elevated risk? &nbsp;|&nbsp; 
          <span className="text-emerald-700 font-bold">2. WHY</span> (SHAP drivers)? &nbsp;|&nbsp; 
          <span className="text-emerald-700 font-bold">3. HOW URGENT</span> (decay rate)? &nbsp;|&nbsp; 
          <span className="text-emerald-700 font-bold">4. WHAT</span> interventions apply? &nbsp;|&nbsp; 
          <span className="text-emerald-700 font-bold">5. HOW TO PRIORITIZE</span> under constraints?
        </p>
      </div>

      {/* Metric Cards Grid with Tactile Extrusion */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-5">
        <div className="neo-box p-5 hover:scale-[1.01] transition-transform duration-300">
          <div className="flex items-center justify-between text-slate-500 text-xs font-semibold mb-2">
            <span>Total Evaluated Students</span>
            <div className="p-1.5 rounded-lg neo-inset text-slate-600">
              <Users className="w-4 h-4" />
            </div>
          </div>
          <div className="text-2xl font-black text-slate-900 font-mono">{summary.total_students.toLocaleString()}</div>
          <p className="text-[11px] text-slate-500 font-medium mt-1">Across {summary.total_schools} District High Schools</p>
        </div>

        <div className="neo-box p-5 hover:scale-[1.01] transition-transform duration-300 border border-amber-300/60">
          <div className="flex items-center justify-between text-amber-700 text-xs font-semibold mb-2">
            <span>Elevated Predicted Risk</span>
            <div className="p-1.5 rounded-lg neo-inset text-amber-600">
              <AlertTriangle className="w-4 h-4" />
            </div>
          </div>
          <div className="text-2xl font-black text-amber-700 font-mono">{summary.elevated_risk_students.toLocaleString()}</div>
          <p className="text-[11px] text-amber-700/80 font-medium mt-1">
            {((summary.elevated_risk_students / summary.total_students) * 100).toFixed(1)}% of cohort population
          </p>
        </div>

        <div className="neo-box p-5 hover:scale-[1.01] transition-transform duration-300 border border-rose-300/60">
          <div className="flex items-center justify-between text-rose-700 text-xs font-semibold mb-2">
            <span>Urgent Caseload (1-30d)</span>
            <div className="p-1.5 rounded-lg neo-inset text-rose-600">
              <Clock className="w-4 h-4" />
            </div>
          </div>
          <div className="text-2xl font-black text-rose-700 font-mono">{summary.urgent_students.toLocaleString()}</div>
          <p className="text-[11px] text-rose-700/80 font-medium mt-1">Rapid multi-term decline</p>
        </div>

        <div className="neo-box p-5 hover:scale-[1.01] transition-transform duration-300 border border-emerald-300/60">
          <div className="flex items-center justify-between text-emerald-700 text-xs font-semibold mb-2">
            <span>Top-10% Policy Precision</span>
            <div className="p-1.5 rounded-lg neo-inset text-emerald-600">
              <Award className="w-4 h-4" />
            </div>
          </div>
          <div className="text-2xl font-black text-emerald-700 font-mono">
            {(summary.champion_model_prec_10 * 100).toFixed(1)}%
          </div>
          <p className="text-[11px] text-emerald-700/80 font-medium mt-1">
            3.22x lift over random targeting
          </p>
        </div>
      </div>

      {/* Interactive Charts Section */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Intervention Capacity & Recall Curve */}
        <div className="lg:col-span-2 neo-box p-6 flex flex-col justify-between">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h4 className="text-sm font-extrabold text-slate-800 tracking-tight">Intervention Capacity Curve (DSSG Methodology)</h4>
              <p className="text-xs text-slate-500 font-medium">How many dropouts are caught if interventions are capped at top K% of students?</p>
            </div>
            <button 
              onClick={onNavigateToStudents}
              className="neo-btn px-3 py-1.5 text-xs text-emerald-700 hover:text-emerald-800 font-bold flex items-center gap-1.5 border border-emerald-300"
            >
              <span>Explore Students</span>
              <ArrowUpRight className="w-3.5 h-3.5" />
            </button>
          </div>

          <div className="h-64 neo-inset p-3 rounded-xl">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={capacityData}>
                <defs>
                  <linearGradient id="recallGrad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#059669" stopOpacity={0.4}/>
                    <stop offset="95%" stopColor="#059669" stopOpacity={0.0}/>
                  </linearGradient>
                </defs>
                <XAxis dataKey="capacity_percent" tick={{ fill: '#64748b', fontSize: 10, fontWeight: 600 }} unit="%" />
                <YAxis tick={{ fill: '#64748b', fontSize: 10, fontWeight: 600 }} unit="%" />
                <Tooltip 
                  contentStyle={{ backgroundColor: '#ffffff', borderColor: '#cad5e5', borderRadius: '12px', fontSize: '11px', boxShadow: '4px 4px 10px #cad5e5', color: '#1e293b' }}
                  formatter={(val: number, name: string) => [
                    `${(val * 100).toFixed(1)}%`,
                    name === 'recall' ? 'Dropouts Reached (Recall)' : 'Intervention Precision'
                  ]}
                />
                <Area type="monotone" dataKey="recall" stroke="#059669" strokeWidth={2.5} fillOpacity={1} fill="url(#recallGrad)" name="recall" />
                <Area type="monotone" dataKey="precision" stroke="#d97706" strokeWidth={2} fillOpacity={0} name="precision" />
              </AreaChart>
            </ResponsiveContainer>
          </div>

          <div className="flex items-center justify-center gap-6 mt-4 text-xs font-semibold text-slate-600">
            <div className="flex items-center gap-2">
              <span className="w-3 h-1 bg-emerald-600 rounded-full"></span>
              <span>Dropouts Reached (Recall@K)</span>
            </div>
            <div className="flex items-center gap-2">
              <span className="w-3 h-1 bg-amber-600 rounded-full"></span>
              <span>Precision@K (Targeting Accuracy)</span>
            </div>
          </div>
        </div>

        {/* Risk Distribution Breakdown */}
        <div className="neo-box p-6 flex flex-col justify-between">
          <div>
            <h4 className="text-sm font-extrabold text-slate-800 tracking-tight mb-1">Student Risk Distribution</h4>
            <p className="text-xs text-slate-500 mb-4 font-medium">Calibrated probability segments across cohort</p>
            <div className="h-44 neo-inset p-2 rounded-xl flex items-center justify-center">
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie
                    data={riskPieData}
                    cx="50%"
                    cy="50%"
                    innerRadius={45}
                    outerRadius={68}
                    paddingAngle={4}
                    dataKey="value"
                  >
                    {riskPieData.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={entry.color} stroke="#ffffff" strokeWidth={2} />
                    ))}
                  </Pie>
                  <Tooltip contentStyle={{ backgroundColor: '#ffffff', borderColor: '#cad5e5', borderRadius: '12px', fontSize: '11px', color: '#1e293b' }} />
                </PieChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="space-y-2 mt-4">
            {riskPieData.map((item) => (
              <div key={item.name} className="neo-box-subtle px-3 py-2 flex items-center justify-between text-xs font-medium">
                <div className="flex items-center gap-2">
                  <span className="w-2.5 h-2.5 rounded-full" style={{ backgroundColor: item.color }}></span>
                  <span className="text-slate-700">{item.name}</span>
                </div>
                <span className="font-bold text-slate-900 font-mono">{item.value.toLocaleString()}</span>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Dominant Risk Factors */}
      <div className="neo-box p-6">
        <h4 className="text-sm font-extrabold text-slate-800 tracking-tight mb-1">Dominant Risk Factors Across District</h4>
        <p className="text-xs text-slate-500 mb-4 font-medium">Aggregated from individual SHAP feature attributions</p>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          {summary.top_district_risk_drivers.map((driver, idx) => (
            <div key={idx} className="neo-box-subtle p-4 border border-slate-200">
              <div className="flex items-center justify-between text-xs font-semibold mb-2">
                <span className="text-slate-800">{driver.driver}</span>
                <span className="text-amber-700 font-mono font-bold">{driver.percentage}%</span>
              </div>
              <div className="w-full neo-inset h-2.5 rounded-full overflow-hidden p-0.5">
                <div 
                  className="bg-gradient-to-r from-amber-500 to-rose-500 h-full rounded-full transition-all duration-500" 
                  style={{ width: `${driver.percentage}%` }}
                ></div>
              </div>
              <p className="text-[11px] text-slate-500 mt-2 font-medium">{driver.affected_students.toLocaleString()} students affected</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};
