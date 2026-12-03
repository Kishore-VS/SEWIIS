import React from 'react';
import { 
  LayoutDashboard, 
  Users, 
  School, 
  SlidersHorizontal, 
  LineChart, 
  Scale, 
  Sparkles, 
  ShieldCheck,
  GraduationCap
} from 'lucide-react';

interface SidebarProps {
  currentTab: string;
  setCurrentTab: (tab: string) => void;
}

export const Sidebar: React.FC<SidebarProps> = ({ currentTab, setCurrentTab }) => {
  const navItems = [
    { id: 'overview', label: 'Executive Overview', icon: LayoutDashboard },
    { id: 'students', label: 'Student Explorer', icon: Users },
    { id: 'interventions', label: 'Intervention Center', icon: Sparkles },
    { id: 'optimizer', label: 'Resource Optimizer', icon: SlidersHorizontal },
    { id: 'schools', label: 'Schools & District', icon: School },
    { id: 'models', label: 'Model Benchmark & XAI', icon: LineChart },
    { id: 'fairness', label: 'Fairness & Data Quality', icon: Scale },
  ];

  return (
    <aside className="w-64 bg-[#ebf0f7] border-r border-[#d4deec] flex flex-col justify-between p-5 shrink-0 select-none">
      <div>
        {/* Brand Header */}
        <div className="neo-box p-3.5 mb-6 flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-emerald-500 to-teal-700 flex items-center justify-center shadow-neo-sm shrink-0">
            <GraduationCap className="w-5 h-5 text-white" />
          </div>
          <div>
            <h1 className="font-extrabold text-xs tracking-tight text-slate-800 uppercase">Early Warning</h1>
            <p className="text-[10px] text-emerald-600 font-mono tracking-wider font-bold">INTELLIGENCE SYSTEM</p>
          </div>
        </div>

        {/* Navigation Items with light neomorphic buttons */}
        <nav className="space-y-3">
          {navItems.map((item) => {
            const Icon = item.icon;
            const active = currentTab === item.id;
            return (
              <button
                key={item.id}
                onClick={() => setCurrentTab(item.id)}
                className={`w-full flex items-center gap-3 px-3.5 py-3 rounded-xl text-xs font-semibold transition-all duration-300 ${
                  active 
                    ? 'neo-inset text-emerald-700 font-bold border border-emerald-400/40 shadow-neo-inset' 
                    : 'neo-btn text-slate-600 hover:text-slate-900'
                }`}
              >
                <Icon className={`w-4 h-4 transition-colors duration-200 ${active ? 'text-emerald-600' : 'text-slate-500'}`} />
                <span className="truncate">{item.label}</span>
              </button>
            );
          })}
        </nav>
      </div>

      {/* Safety & Protocol Card */}
      <div className="neo-box p-3.5 text-xs">
        <div className="flex items-center gap-2 text-emerald-700 font-bold mb-1">
          <ShieldCheck className="w-4 h-4 text-emerald-600" />
          <span className="text-[11px] uppercase tracking-wider">Decision Support</span>
        </div>
        <p className="text-[11px] text-slate-500 leading-relaxed font-medium">
          Calibrated guidance. Counselors maintain autonomous decision authority.
        </p>
      </div>
    </aside>
  );
};
