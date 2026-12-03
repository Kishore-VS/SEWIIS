import React, { useState, useEffect } from 'react';
import { 
  Search, 
  ChevronLeft, 
  ChevronRight, 
  ExternalLink,
  SlidersHorizontal,
  ArrowUpDown
} from 'lucide-react';
import { StudentSummary, StudentListResponse } from '../types';
import { RiskBadge } from '../components/RiskBadge';
import { UrgencyBadge } from '../components/UrgencyBadge';
import { StudentProfileModal } from './StudentProfileModal';

export const StudentExplorer: React.FC = () => {
  const [students, setStudents] = useState<StudentSummary[]>([]);
  const [totalCount, setTotalCount] = useState(0);
  const [page, setPage] = useState(1);
  const [pageSize] = useState(15);
  const [search, setSearch] = useState('');
  const [riskFilter, setRiskFilter] = useState('');
  const [urgencyFilter, setUrgencyFilter] = useState('');
  const [schoolFilter, setSchoolFilter] = useState('');
  const [sortBy, setSortBy] = useState('predicted_risk');
  const [sortOrder, setSortOrder] = useState('desc');
  const [loading, setLoading] = useState(true);

  const [selectedStudentId, setSelectedStudentId] = useState<string | null>(null);

  const fetchStudents = () => {
    setLoading(true);
    const params = new URLSearchParams({
      page: page.toString(),
      page_size: pageSize.toString(),
      sort_by: sortBy,
      sort_order: sortOrder,
    });
    if (search) params.append('search', search);
    if (riskFilter) params.append('risk_band', riskFilter);
    if (urgencyFilter) params.append('urgency_band', urgencyFilter);
    if (schoolFilter) params.append('school_id', schoolFilter);

    fetch(`/api/v1/students?${params.toString()}`)
      .then(res => res.json())
      .then((data: StudentListResponse) => {
        setStudents(data.students || []);
        setTotalCount(data.total_count || 0);
        setLoading(false);
      })
      .catch(err => {
        console.error('Failed to load students:', err);
        setLoading(false);
      });
  };

  useEffect(() => {
    fetchStudents();
  }, [page, sortBy, sortOrder, riskFilter, urgencyFilter, schoolFilter]);

  const handleSearchSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setPage(1);
    fetchStudents();
  };

  const totalPages = Math.ceil(totalCount / pageSize) || 1;

  return (
    <div className="space-y-5">
      {/* Search and Filters Bar with Light Neomorphic Inset Fields */}
      <div className="neo-box p-5 flex flex-wrap items-center justify-between gap-4">
        <form onSubmit={handleSearchSubmit} className="relative flex-1 min-w-[260px]">
          <Search className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            placeholder="Search student by ID (e.g. STU_00102)..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="w-full neo-inset pl-10 pr-4 py-2.5 text-xs text-slate-800 placeholder-slate-400 focus:outline-none focus:ring-1 focus:ring-emerald-500 font-medium transition-all"
          />
        </form>

        <div className="flex flex-wrap items-center gap-3">
          <select
            value={riskFilter}
            onChange={(e) => { setRiskFilter(e.target.value); setPage(1); }}
            className="neo-btn px-3.5 py-2.5 text-xs text-slate-700 font-semibold focus:outline-none cursor-pointer"
          >
            <option value="">All Risk Bands</option>
            <option value="CRITICAL">Critical Risk</option>
            <option value="HIGH">Elevated Risk</option>
            <option value="MODERATE">Moderate Risk</option>
            <option value="LOW">On Track</option>
          </select>

          <select
            value={urgencyFilter}
            onChange={(e) => { setUrgencyFilter(e.target.value); setPage(1); }}
            className="neo-btn px-3.5 py-2.5 text-xs text-slate-700 font-semibold focus:outline-none cursor-pointer"
          >
            <option value="">All Urgency Levels</option>
            <option value="CRITICAL">Urgent (1-2 wks)</option>
            <option value="HIGH">High Priority (30d)</option>
            <option value="MODERATE">Moderate (60d)</option>
            <option value="LOW">Routine Cycle</option>
          </select>

          <select
            value={`${sortBy}-${sortOrder}`}
            onChange={(e) => {
              const [sb, so] = e.target.value.split('-');
              setSortBy(sb);
              setSortOrder(so);
              setPage(1);
            }}
            className="neo-btn px-3.5 py-2.5 text-xs text-slate-700 font-semibold focus:outline-none cursor-pointer"
          >
            <option value="predicted_risk-desc">Sort: Highest Risk</option>
            <option value="urgency_score-desc">Sort: Highest Urgency</option>
            <option value="gpa_current-asc">Sort: Lowest GPA</option>
            <option value="attendance_rate_current-asc">Sort: Lowest Attendance</option>
          </select>
        </div>
      </div>

      {/* Student Table with Soft Neomorphic Container */}
      <div className="neo-box overflow-hidden shadow-neo-md">
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs border-collapse">
            <thead>
              <tr className="bg-[#e2e9f3] text-slate-600 border-b border-slate-300">
                <th className="py-3.5 px-4 font-bold tracking-wider uppercase text-[10px]">Student ID</th>
                <th className="py-3.5 px-4 font-bold tracking-wider uppercase text-[10px]">School</th>
                <th className="py-3.5 px-4 font-bold tracking-wider uppercase text-[10px]">Calibrated Risk</th>
                <th className="py-3.5 px-4 font-bold tracking-wider uppercase text-[10px]">Urgency Status</th>
                <th className="py-3.5 px-4 font-bold tracking-wider uppercase text-[10px]">Current GPA</th>
                <th className="py-3.5 px-4 font-bold tracking-wider uppercase text-[10px]">Attendance</th>
                <th className="py-3.5 px-4 font-bold tracking-wider uppercase text-[10px]">Top SHAP Driver</th>
                <th className="py-3.5 px-4 font-bold tracking-wider uppercase text-[10px] text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-200">
              {loading ? (
                <tr>
                  <td colSpan={8} className="py-14 text-center text-slate-500">
                    <div className="inline-block animate-spin rounded-full h-6 w-6 border-b-2 border-emerald-600 mb-2"></div>
                    <p className="font-semibold text-xs">Loading Student Caseload...</p>
                  </td>
                </tr>
              ) : students.length === 0 ? (
                <tr>
                  <td colSpan={8} className="py-14 text-center text-slate-500 font-semibold">
                    No students found matching the selected filter criteria.
                  </td>
                </tr>
              ) : (
                students.map((student) => {
                  const topRisk = student.top_risk_factors[0];
                  return (
                    <tr 
                      key={student.student_id} 
                      onClick={() => setSelectedStudentId(student.student_id)}
                      className="hover:bg-[#e4ebf5] transition-colors duration-200 cursor-pointer"
                    >
                      <td className="py-3.5 px-4 font-mono font-bold text-emerald-800">
                        {student.student_id}
                      </td>
                      <td className="py-3.5 px-4 text-slate-700 font-medium">
                        {student.school_id}
                      </td>
                      <td className="py-3.5 px-4">
                        <RiskBadge band={student.risk_band} score={student.predicted_risk} />
                      </td>
                      <td className="py-3.5 px-4">
                        <UrgencyBadge band={student.urgency_band} />
                      </td>
                      <td className="py-3.5 px-4">
                        <span className={`font-mono font-bold ${student.gpa_current < 65 ? 'text-rose-700 font-black' : 'text-slate-800'}`}>
                          {student.gpa_current.toFixed(1)}
                        </span>
                      </td>
                      <td className="py-3.5 px-4">
                        <span className={`font-mono font-bold ${(student.attendance_rate_current * 100) < 85 ? 'text-amber-700 font-black' : 'text-slate-800'}`}>
                          {(student.attendance_rate_current * 100).toFixed(1)}%
                        </span>
                      </td>
                      <td className="py-3.5 px-4 max-w-xs truncate text-slate-700 font-medium">
                        {topRisk ? (
                          <span className="inline-flex items-center gap-1.5 text-amber-800 font-semibold">
                            <span className="w-1.5 h-1.5 rounded-full bg-amber-500"></span>
                            {topRisk.display_name}
                          </span>
                        ) : (
                          <span className="text-slate-400">No elevated risk factors</span>
                        )}
                      </td>
                      <td className="py-3.5 px-4 text-right">
                        <button
                          onClick={(e) => {
                            e.stopPropagation();
                            setSelectedStudentId(student.student_id);
                          }}
                          className="neo-btn px-3 py-1.5 text-emerald-800 hover:text-emerald-900 bg-emerald-50/60 text-[11px] font-bold inline-flex items-center gap-1.5 border border-emerald-300"
                        >
                          <span>Profile 360</span>
                          <ExternalLink className="w-3 h-3" />
                        </button>
                      </td>
                    </tr>
                  );
                })
              )}
            </tbody>
          </table>
        </div>

        {/* Pagination Footer */}
        <div className="bg-[#e2e9f3] px-5 py-3.5 border-t border-slate-300 flex items-center justify-between text-xs font-semibold text-slate-600">
          <span>Showing {students.length} of {totalCount.toLocaleString()} students</span>
          <div className="flex items-center gap-3">
            <button
              onClick={() => setPage(p => Math.max(1, p - 1))}
              disabled={page <= 1}
              className="p-1.5 neo-btn disabled:opacity-30 disabled:cursor-not-allowed text-slate-700"
            >
              <ChevronLeft className="w-4 h-4" />
            </button>
            <span className="px-2 font-mono text-slate-800 font-bold">Page {page} of {totalPages}</span>
            <button
              onClick={() => setPage(p => Math.min(totalPages, p + 1))}
              disabled={page >= totalPages}
              className="p-1.5 neo-btn disabled:opacity-30 disabled:cursor-not-allowed text-slate-700"
            >
              <ChevronRight className="w-4 h-4" />
            </button>
          </div>
        </div>
      </div>

      {/* Student 360 & XAI Modal */}
      {selectedStudentId && (
        <StudentProfileModal
          studentId={selectedStudentId}
          onClose={() => setSelectedStudentId(null)}
        />
      )}
    </div>
  );
};
