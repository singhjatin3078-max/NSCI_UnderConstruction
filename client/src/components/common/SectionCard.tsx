import React from 'react';

interface SectionCardProps {
  title?: string;
  children: React.ReactNode;
  className?: string;
}

export default function SectionCard({ title, children, className = '' }: SectionCardProps) {
  return (
    <div className={`bg-slate-900 border border-slate-800 rounded-xl p-6 shadow-lg space-y-4 ${className}`}>
      {title && (
        <h2 className="text-xl font-bold text-white border-b border-slate-800 pb-2">
          {title}
        </h2>
      )}
      <div className="space-y-4">
        {children}
      </div>
    </div>
  );
}
