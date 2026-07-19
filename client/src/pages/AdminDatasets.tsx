import { useNavigate } from 'react-router-dom';

export default function AdminDatasets() {
  const navigate = useNavigate();

  return (
    <div className="min-h-screen bg-slate-950 text-white flex flex-col items-center justify-center p-8 space-y-6">
      <h1 className="text-2xl font-bold tracking-tight text-white">
        Dataset Management
      </h1>
      <button
        type="button"
        onClick={() => navigate('/admin/dashboard')}
        className="inline-flex items-center justify-center px-4 py-2 text-sm font-semibold text-slate-400 hover:text-white bg-slate-900 border border-slate-800 rounded-lg transition-colors cursor-pointer"
      >
        Back to Dashboard
      </button>
    </div>
  );
}
