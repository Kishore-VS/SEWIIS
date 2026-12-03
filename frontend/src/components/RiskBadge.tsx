import React from 'react';

interface RiskBadgeProps {
  band: string;
  score?: number;
}

export const RiskBadge: React.FC<RiskBadgeProps> = ({ band, score }) => {
  const normalized = (band || 'LOW').toUpperCase();
  
  const styles: Record<string, { bg: string; text: string; dot: string; label: string }> = {
    CRITICAL: { bg: 'bg-rose-50 border-rose-300/80', text: 'text-rose-800', dot: 'bg-rose-600', label: 'Critical Risk' },
    HIGH: { bg: 'bg-red-50 border-red-300/80', text: 'text-red-800', dot: 'bg-red-600', label: 'Elevated Risk' },
    ELEVATED: { bg: 'bg-amber-50 border-amber-300/80', text: 'text-amber-800', dot: 'bg-amber-600', label: 'Elevated' },
    MODERATE: { bg: 'bg-yellow-50 border-yellow-300/80', text: 'text-yellow-800', dot: 'bg-yellow-600', label: 'Moderate' },
    LOW: { bg: 'bg-emerald-50 border-emerald-300/80', text: 'text-emerald-800', dot: 'bg-emerald-600', label: 'On Track' },
  };

  const current = styles[normalized] || styles.LOW;

  return (
    <span className={`inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-[11px] font-bold border ${current.bg} ${current.text} shadow-neo-sm transition-all duration-300`}>
      <span className={`w-1.5 h-1.5 rounded-full ${current.dot}`}></span>
      {score !== undefined ? `${(score * 100).toFixed(0)}% • ${current.label}` : current.label}
    </span>
  );
};
