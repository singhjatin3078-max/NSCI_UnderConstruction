interface EmptyStateProps {
  heading: string;
  description: string;
  buttonText?: string;
  onButtonClick?: () => void;
}

export default function EmptyState({
  heading,
  description,
  buttonText,
  onButtonClick,
}: EmptyStateProps) {
  return (
    <div className="flex flex-col items-center justify-center py-20 px-6 bg-slate-900 border border-slate-800 rounded-xl text-center space-y-4 max-w-md mx-auto">
      <div className="space-y-1">
        <h3 className="text-lg font-bold text-white">{heading}</h3>
        <p className="text-sm text-slate-400 leading-relaxed">{description}</p>
      </div>
      {buttonText && onButtonClick && (
        <button
          type="button"
          onClick={onButtonClick}
          className="inline-flex items-center justify-center px-4 py-2 text-xs font-semibold text-white bg-indigo-600 hover:bg-indigo-500 rounded-lg transition-colors cursor-pointer"
        >
          {buttonText}
        </button>
      )}
    </div>
  );
}
