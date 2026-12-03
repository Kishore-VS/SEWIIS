import React from 'react';
import { Calendar, UserCheck, Sparkles } from 'lucide-react';

interface HeaderProps {
  title: string;
  subtitle: string;
}

export const Header: React.FC<HeaderProps> = ({ title, subtitle }) => {
  return (
    <header className="h-20 bg-[#ebf0f7] border-b border-[#d4deec] px-8 flex items-center justify-between shrink-0">
      <div>
        <h2 className="text-base font-extrabold text-slate-800 tracking-tight">{title}</h2>
        <p className="text-xs text-slate-500 font-medium">{subtitle}</p>
      </div>

      <div className="flex items-center gap-4">
        {/* Model status pill */}
        <div className="neo-pill px-3.5 py-1.5 flex items-center gap-2 text-xs font-semibold text-emerald-800 bg-emerald-50/50 border border-emerald-300/60 shadow-neo-sm">
          <span className="relative flex h-2 w-2">
            <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
            <span className="relative inline-flex rounded-full h-2 w-2 bg-emerald-600"></span>
          </span>
          <span>Champion: ExtraTrees (Prec@10: 88.0%)</span>
        </div>

        {/* Prediction Cutoff pill */}
        <div className="neo-pill px-3.5 py-1.5 flex items-center gap-2 text-xs font-mono font-medium text-slate-700 shadow-neo-sm">
          <Calendar className="w-3.5 h-3.5 text-slate-500" />
          <span>Cutoff: 2022-T</span>
        </div>

        {/* User profile */}
        <div className="neo-box p-1.5 pr-3 flex items-center gap-2.5">
          <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-emerald-100 to-teal-200 border border-emerald-300/50 flex items-center justify-center text-xs font-bold text-emerald-700 shadow-neo-sm">
            <UserCheck className="w-4 h-4 text-emerald-700" />
          </div>
          <div className="text-left">
            <p className="text-xs font-bold text-slate-800 leading-tight">District Counselor</p>
            <p className="text-[10px] text-slate-500 font-mono font-medium">Lead Caseload</p>
          </div>
        </div>
      </div>
    </header>
  );
};
