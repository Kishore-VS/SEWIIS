import React, { useState, useEffect } from 'react';
import { ArrowRight, TrendingUp, DollarSign, Users, Award } from 'lucide-react';
import { OptimizationResponse } from '../types';

export const ResourceOptimizerView: React.FC = () => {
  const [budget, setBudget] = useState<number>(50000);
  const [tutoringSlots, setTutoringSlots] = useState<number>(150);
  const [counselorHours, setCounselorHours] = useState<number>(80);
  const [materialGrants, setMaterialGrants] = useState<number>(60);
  const [data, setData] = useState<OptimizationResponse | null>(null);
  const [loading, setLoading] = useState(false);

  const runOptimizer = () => {
    setLoading(true);
    fetch('/api/v1/allocation/optimize', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        total_budget: budget,
        capacities: {
          tutoring_slots: tutoringSlots,
          counselor_hours: counselorHours,
          material_grants: materialGrants,
          attendance_outreach_hours: 100,
          family_liaison_hours: 40
        }
      })
    })
      .then(res => res.json())
      .then(resData => {
        setData(resData);
        setLoading(false);
      })
      .catch(err => {
        console.error('Optimization error:', err);
        setLoading(false);
      });
  };

  useEffect(() => {
    runOptimizer();
  }, []);

  return (
    <div className="space-y-6">
      {/* Control Panel Card with Neomorphic Sliders */}
      <div className="neo-box p-6">
        <div className="flex items-center justify-between mb-5">
          <div>
            <h3 className="text-sm font-extrabold text-slate-800 tracking-tight">Multi-Constraint Resource Allocation Optimizer</h3>
            <p className="text-xs text-slate-500 font-medium">Integer program maximizing total student retention under strict district resource ceilings</p>
          </div>
          <button
            onClick={runOptimizer}
            disabled={loading}
            className="neo-btn px-4 py-2.5 text-white bg-emerald-700 hover:bg-emerald-800 rounded-xl text-xs font-bold transition-all flex items-center gap-2 shadow-neo-sm"
          >
            {loading ? 'Solving ILP...' : 'Run Optimization Solver'}
            <ArrowRight className="w-3.5 h-3.5" />
          </button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-4 gap-5">
          <div className="neo-box-subtle p-3.5">
            <div className="flex items-center justify-between text-xs font-bold text-slate-700 mb-2">
              <span>District Budget:</span>
              <span className="font-mono text-emerald-800 font-black">${budget.toLocaleString()}</span>
            </div>
            <input
              type="range"
              min="10000"
              max="100000"
              step="5000"
              value={budget}
              onChange={(e) => setBudget(Number(e.target.value))}
              className="w-full"
            />
          </div>

          <div className="neo-box-subtle p-3.5">
            <div className="flex items-center justify-between text-xs font-bold text-slate-700 mb-2">
              <span>Tutoring Seats:</span>
              <span className="font-mono text-sky-800 font-black">{tutoringSlots} slots</span>
            </div>
            <input
              type="range"
              min="20"
              max="300"
              step="10"
              value={tutoringSlots}
              onChange={(e) => setTutoringSlots(Number(e.target.value))}
              className="w-full"
            />
          </div>

          <div className="neo-box-subtle p-3.5">
            <div className="flex items-center justify-between text-xs font-bold text-slate-700 mb-2">
              <span>Counselor Hours:</span>
              <span className="font-mono text-purple-800 font-black">{counselorHours} slots</span>
            </div>
            <input
              type="range"
              min="20"
              max="200"
              step="10"
              value={counselorHours}
              onChange={(e) => setCounselorHours(Number(e.target.value))}
              className="w-full"
            />
          </div>

          <div className="neo-box-subtle p-3.5">
            <div className="flex items-center justify-between text-xs font-bold text-slate-700 mb-2">
              <span>Transit Grants:</span>
              <span className="font-mono text-amber-800 font-black">{materialGrants} grants</span>
            </div>
            <input
              type="range"
              min="10"
              max="150"
              step="5"
              value={materialGrants}
              onChange={(e) => setMaterialGrants(Number(e.target.value))}
              className="w-full"
            />
          </div>
        </div>
      </div>

      {/* Comparison: Naive vs Constraint-Aware Optimization */}
      {data && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {/* Naive Strategy */}
          <div className="neo-box p-6 border border-slate-200">
            <div className="flex items-center justify-between mb-4">
              <div>
                <h4 className="text-xs font-extrabold text-slate-600 uppercase tracking-wider">Strategy A: Naive Risk-Only Order</h4>
                <p className="text-[11px] text-slate-500 font-medium">Greedily fills first available slots without matching criteria</p>
              </div>
              <span className="neo-pill px-2.5 py-1 text-slate-700 text-xs font-mono font-bold">Baseline</span>
            </div>

            <div className="grid grid-cols-2 gap-3 mb-4">
              <div className="neo-inset p-3.5">
                <div className="text-xs text-slate-500 font-semibold">Students Served</div>
                <div className="text-xl font-black text-slate-800 font-mono mt-1">{data.naive_strategy.students_served}</div>
              </div>
              <div className="neo-inset p-3.5">
                <div className="text-xs text-slate-500 font-semibold">Dropouts Prevented</div>
                <div className="text-xl font-black text-slate-800 font-mono mt-1">{data.naive_strategy.expected_dropouts_prevented}</div>
              </div>
            </div>

            <div className="text-xs text-slate-600 font-medium space-y-1.5 pt-2 border-t border-slate-200">
              <div>Budget Spent: <span className="font-mono text-slate-800 font-bold">${data.naive_strategy.budget_spent.toLocaleString()}</span></div>
              <div>Cost Per Prevented Dropout: <span className="font-mono text-slate-800 font-bold">${data.naive_strategy.cost_per_prevented_dropout.toLocaleString()}</span></div>
            </div>
          </div>

          {/* Optimized Strategy */}
          <div className="neo-box p-6 border border-emerald-400 bg-emerald-50/20">
            <div className="flex items-center justify-between mb-4">
              <div>
                <h4 className="text-xs font-black text-emerald-900 uppercase tracking-wider">Strategy B: Constraint-Aware Optimized</h4>
                <p className="text-[11px] text-emerald-700 font-medium">Integer program maximizing retention outcome per budget dollar</p>
              </div>
              <span className="neo-pill px-3 py-1 bg-emerald-100 text-emerald-900 text-xs font-mono font-black border border-emerald-400 shadow-neo-sm">
                +{data.optimized_strategy.efficiency_gain_percent}% Impact
              </span>
            </div>

            <div className="grid grid-cols-2 gap-3 mb-4">
              <div className="neo-inset p-3.5 border border-emerald-200">
                <div className="text-xs text-slate-500 font-semibold">Students Served</div>
                <div className="text-xl font-black text-emerald-800 font-mono mt-1">{data.optimized_strategy.students_served}</div>
              </div>
              <div className="neo-inset p-3.5 border border-emerald-200">
                <div className="text-xs text-slate-500 font-semibold">Dropouts Prevented</div>
                <div className="text-xl font-black text-emerald-800 font-mono mt-1">{data.optimized_strategy.expected_dropouts_prevented}</div>
              </div>
            </div>

            <div className="text-xs text-slate-700 font-medium space-y-1.5 pt-2 border-t border-slate-200">
              <div>Budget Spent: <span className="font-mono text-emerald-800 font-black">${data.optimized_strategy.budget_spent.toLocaleString()}</span></div>
              <div>Cost Per Prevented Dropout: <span className="font-mono text-emerald-800 font-black">${data.optimized_strategy.cost_per_prevented_dropout.toLocaleString()}</span></div>
            </div>
          </div>
        </div>
      )}

      {/* Allocation Sample Table */}
      {data && (
        <div className="neo-box p-6">
          <h4 className="text-sm font-extrabold text-slate-800 mb-3 tracking-tight">Optimized Allocation Roster (Sample)</h4>
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs border-collapse font-medium">
              <thead>
                <tr className="bg-[#e2e9f3] text-slate-600 border-b border-slate-300">
                  <th className="py-3 px-3.5 font-bold uppercase text-[10px]">Student ID</th>
                  <th className="py-3 px-3.5 font-bold uppercase text-[10px]">School</th>
                  <th className="py-3 px-3.5 font-bold uppercase text-[10px]">Assigned Intervention</th>
                  <th className="py-3 px-3.5 font-bold uppercase text-[10px]">Allocated Resource</th>
                  <th className="py-3 px-3.5 font-bold uppercase text-[10px]">Estimated Cost</th>
                  <th className="py-3 px-3.5 font-bold uppercase text-[10px] text-right">Priority Index</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-200">
                {data.allocated_students_sample.slice(0, 12).map((item, idx) => (
                  <tr key={idx} className="hover:bg-[#e4ebf5] transition-colors">
                    <td className="py-3 px-3.5 font-mono font-bold text-emerald-800">{item.student_id}</td>
                    <td className="py-3 px-3.5 text-slate-700">{item.school_id}</td>
                    <td className="py-3 px-3.5 text-slate-800 font-bold">{item.allocated_intervention}</td>
                    <td className="py-3 px-3.5 font-mono text-slate-600">{item.capacity_type}</td>
                    <td className="py-3 px-3.5 font-mono text-slate-800 font-bold">${item.cost}</td>
                    <td className="py-3 px-3.5 text-right font-mono text-emerald-800 font-black">
                      {(item.priority_index * 100).toFixed(0)}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
};
