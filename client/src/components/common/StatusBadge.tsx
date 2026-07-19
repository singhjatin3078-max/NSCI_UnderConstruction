interface StatusBadgeProps {
  status:
    | 'Pending'
    | 'Approved'
    | 'Rejected'
    | 'Uploaded'
    | 'Not Uploaded'
    | 'Under Review'
    | 'Completed'
    | string;
}

export default function StatusBadge({ status }: StatusBadgeProps) {
  const getColors = (val: string) => {
    switch (val) {
      case 'Approved':
      case 'Completed':
        return 'text-green-400 bg-green-950/40 border-green-900/60';
      case 'Uploaded':
        return 'text-green-400 bg-green-950/40 border-green-900/60';
      case 'Rejected':
      case 'Not Uploaded':
        return 'text-red-400 bg-red-950/40 border-red-900/60';
      case 'Under Review':
        return 'text-amber-400 bg-amber-950/40 border-amber-900/60';
      case 'Pending':
      default:
        return 'text-slate-400 bg-slate-900 border-slate-700/60';
    }
  };

  return (
    <span
      className={`inline-flex items-center px-2.5 py-0.5 rounded text-xs font-semibold border ${getColors(
        status
      )}`}
    >
      {status}
    </span>
  );
}
