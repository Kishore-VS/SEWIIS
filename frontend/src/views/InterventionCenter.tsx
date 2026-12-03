import React, { useState, useEffect } from 'react';
import { Sparkles, BookOpen, Clock, HeartHandshake, Bus, Users } from 'lucide-react';
import { StudentSummary } from '../types';
import { RiskBadge } from '../components/RiskBadge';

export const InterventionCenter: React.FC<{ onSelectStudent: (id: string) => void }> = ({ onSelectStudent }) => {
  const [students, setStudents] = useState<StudentSummary[]>([]);
  const [selectedCategory, setSelectedCategory] = useState<string>('ALL');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('/api/v1/students?page_size=100&sort_by=urgency_score&sort_order=desc')
      .then(res => res.json())
      .then(data => {
        setStudents(data.students || []);
        setLoading(false);
      })
      .catch(err => {
        console.error('Failed to load intervention queue:', err);
        setLoading(false);
      });
  }, []);

  const categories = [
    { id: 'ALL', label: 'All Interventions', icon: Sparkles, color: 'text-emerald-600' },
    { id: 'ACADEMIC_TUTORING', label: 'Academic Tutoring', icon: BookOpen, color: 'text-sky-600' },
    { id: 'ATTENDANCE_OUTREACH', label: 'Attendance Outreach', icon: Clock, color: 'text-amber-600' },
    { id: 'COUNSELOR_MENTORING', label: 'Counselor Mentoring', icon: HeartHandshake, color: 'text-purple-600' },
    { id: 'TRANSPORT_MATERIAL_AID', label: 'Transport & Aid', icon: Bus, color: 'text-teal-600' },
    { id: 'FAMILY_ENGAGEMENT', label: 'Family Collaboration', icon: Users, color: 'text-pink-600' },
  ];

  const filteredStudents = selectedCategory === 'ALL'
    ? students
    : students.filter(s => s.recommendations?.some(r => r.category === selectedCategory));

  return (
    <div className="space-y-6">
      {/* Category Neomorphic Filter Pills */}
      <div className="grid grid-cols-2 md:grid-cols-6 gap-3">
        {categories.map(cat => {
          const Icon = cat.icon;
          const active = selectedCategory === cat.id;
          return (
            <button
              key={cat.id}
              onClick={() => setSelectedCategory(cat.id)}
              className={`p-3.5 rounded-xl text-left transition-all duration-300 ${
                active 
                  ? 'neo-inset border border-emerald-400 bg-emerald-50/50 shadow-neo-inset font-bold' 
                  : 'neo-btn hover:border-slate-300'
              }`}
            >
              <Icon className={`w-5 h-5 ${cat.color} mb-2`} />
              <div className={`text-xs font-bold ${active ? 'text-emerald-900' : 'text-slate-700'}`}>{cat.label}</div>
            </button>
          );
        })}
      </div>

      {/* Caseload Queue Table */}
      <div className="neo-box p-6">
        <div className="flex items-center justify-between mb-5">
          <div>
            <h3 className="text-sm font-extrabold text-slate-800 tracking-tight">Intervention Prioritization Caseload</h3>
            <p className="text-xs text-slate-500 font-medium">Ranked by combined probability and acute multi-term decay velocity</p>
          </div>
          <span className="neo-pill px-3.5 py-1 text-xs text-slate-800 font-mono font-bold border border-slate-300">
            {filteredStudents.length} Active Referrals
          </span>
        </div>

        <div className="space-y-3">
          {loading ? (
            <div className="text-center py-12 text-slate-500">
              <div className="inline-block animate-spin rounded-full h-6 w-6 border-b-2 border-emerald-600 mb-2"></div>
              <p className="text-xs font-semibold">Loading intervention queue...</p>
            </div>
          ) : filteredStudents.length === 0 ? (
            <div className="text-center py-12 text-slate-500 text-xs font-medium">
              No students currently queued for this intervention category.
            </div>
          ) : (
            filteredStudents.slice(0, 20).map(s => {
              const topRec = s.recommendations?.[0];
              return (
                <div 
                  key={s.student_id}
                  onClick={() => onSelectStudent(s.student_id)}
                  className="neo-box-subtle p-4 hover:scale-[1.008] transition-all duration-300 cursor-pointer flex flex-col md:flex-row items-start md:items-center justify-between gap-4"
                >
                  <div className="flex items-center gap-3.5">
                    <div className="w-10 h-10 rounded-xl neo-box flex items-center justify-center font-mono text-xs font-black text-emerald-800 bg-emerald-50">
                      {s.student_id.slice(-3)}
                    </div>
                    <div>
                      <div className="flex items-center gap-2">
                        <span className="font-mono font-bold text-slate-800 text-xs">{s.student_id}</span>
                        <RiskBadge band={s.risk_band} score={s.predicted_risk} />
                        <span className="text-[11px] text-slate-500 font-semibold">• {s.action_window}</span>
                      </div>
                      <p className="text-[11px] text-slate-500 mt-1 font-medium">
                        School: <span className="text-slate-800 font-semibold">{s.school_id}</span> | GPA: {s.gpa_current.toFixed(1)} | Attendance: {(s.attendance_rate_current * 100).toFixed(0)}%
                      </p>
                    </div>
                  </div>

                  {topRec && (
                    <div className="flex items-center gap-3">
                      <div className="text-right">
                        <div className="text-xs font-bold text-emerald-900">{topRec.title}</div>
                        <div className="text-[10px] text-slate-500 font-mono font-bold">Match Quality: {(topRec.match_score * 100).toFixed(0)}%</div>
                      </div>
                      <button className="neo-btn px-3.5 py-1.5 text-emerald-800 hover:text-white hover:bg-emerald-700 bg-emerald-50/70 border border-emerald-300 text-xs font-bold transition-all shadow-neo-sm">
                        Assign Support
                      </button>
                    </div>
                  )}
                </div>
              );
            })
          )}
        </div>
      </div>
    </div>
  );
};
