import { useNavigate } from 'react-router-dom';

const adminFeatures = [
  {
    title: 'Manage Bank Policies',
    description: 'Upload and update bank policy documents.',
    path: '/admin/policies',
  },
  {
    title: 'Manage Datasets',
    description: 'Upload datasets required for AI model training.',
    path: '/admin/datasets',
  },
  {
    title: 'User Management',
    description: 'Manage Bank Officers and Company accounts.',
    path: '/admin/users',
  },
  {
    title: 'System Information',
    description: 'View basic information about the platform.',
    path: '/admin/system',
  },
];

export default function AdminDashboard() {
  const navigate = useNavigate();

  return (
    <div className="min-h-screen bg-slate-950 text-white p-8 space-y-8 max-w-5xl mx-auto">
      {/* Header */}
      <div className="border-b border-slate-800 pb-5 space-y-1">
        <h1 className="text-3xl font-bold tracking-tight text-white">
          Administrator Dashboard
        </h1>
        <p className="text-sm text-slate-400">
          Manage the AI Commercial Loan Underwriting System.
        </p>
      </div>

      {/* Grid of Admin Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {adminFeatures.map((feat, idx) => (
          <div
            key={idx}
            className="bg-slate-900 border border-slate-800 rounded-xl p-6 flex flex-col justify-between space-y-6 hover:border-slate-700 transition-colors shadow-lg"
          >
            <div className="space-y-2">
              <h2 className="text-lg font-bold text-slate-200">{feat.title}</h2>
              <p className="text-sm text-slate-400 leading-relaxed">{feat.description}</p>
            </div>
            <button
              type="button"
              onClick={() => navigate(feat.path)}
              className="inline-flex items-center justify-center w-full sm:w-auto self-start px-5 py-2 text-sm font-semibold text-white bg-indigo-600 hover:bg-indigo-500 rounded-lg transition-colors cursor-pointer"
            >
              Open
            </button>
          </div>
        ))}
      </div>
    </div>
  );
}
