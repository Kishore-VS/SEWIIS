import React from 'react';

interface UrgencyBadgeProps {
  band: string;
}

export const UrgencyBadge: React.FC<UrgencyBadgeProps> = ({ band }) => {
  const normalized = (band || 'LOW').toUpperCase();

  const styles: Record<string, { bg: string; text: string; label: string }> = {
    CRITICAL: { bg: 'bg-rose-100 border-rose-300/80 shadow-neo-sm', text: 'text-rose-900', label: 'Urgent (1-2 wks)' },
    HIGH: { bg: 'bg-orange-100 border-orange-300/80 shadow-neo-sm', text: 'text-orange-900', label: 'High Priority (30d)' },
    MODERATE: { bg: 'bg-blue-50 border-blue-200 shadow-neo-sm', text: 'text-blue-900', label: 'Monitor (60d)' },
    LOW: { bg: 'bg-slate-100 border-slate-200 shadow-neo-sm', text: 'text-slate-700', label: 'Routine Cycle' },
  };

  const current = styles[normalized] || styles.LOW;

  return (
    <span className={`inline-flex items-center px-2.5 py-0.5 rounded-lg text-[10px] font-mono font-bold border ${current.bg} ${current.text}`}>
      {current.label}
    </span>
  );
};
