interface LoadingPlaceholderProps {
  message?: string;
}

export default function LoadingPlaceholder({ message = 'Loading...' }: LoadingPlaceholderProps) {
  return (
    <div className="flex flex-col items-center justify-center py-12 space-y-4">
      <div className="w-8 h-8 border-2 border-indigo-600 border-t-transparent rounded-full animate-spin"></div>
      <p className="text-sm text-slate-400">{message}</p>
    </div>
  );
}
