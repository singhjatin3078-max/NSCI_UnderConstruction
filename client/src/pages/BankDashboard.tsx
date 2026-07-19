import { useNavigate } from 'react-router-dom';

interface Application {
  id: string;
  companyName: string;
  loanAmount: string;
  applicationDate: string;
  status: 'Pending Review' | 'Under Review' | 'Approved' | 'Rejected';
}

const sampleApplications: Application[] = [
  {
    id: 'APP-2026-001',
    companyName: 'Acme Industrial Corp',
    loanAmount: '$5,000,000',
    applicationDate: '2026-07-01',
    status: 'Pending Review',
  },
  {
    id: 'APP-2026-002',
    companyName: 'Global Logistics Solutions',
    loanAmount: '$2,500,000',
    applicationDate: '2026-07-03',
    status: 'Under Review',
  },
  {
    id: 'APP-2026-003',
    companyName: 'Apex BioTech Labs',
    loanAmount: '$8,200,000',
    applicationDate: '2026-07-05',
    status: 'Approved',
  },
  {
    id: 'APP-2026-004',
    companyName: 'Vortex Retail Chain',
    loanAmount: '$1,200,000',
    applicationDate: '2026-07-08',
    status: 'Rejected',
  },
  {
    id: 'APP-2026-005',
    companyName: 'Horizon Renewable Energy',
    loanAmount: '$12,000,000',
    applicationDate: '2026-07-10',
    status: 'Pending Review',
  },
];

export default function BankDashboard() {
  const navigate = useNavigate();

  const getStatusBadgeClass = (status: Application['status']) => {
    switch (status) {
      case 'Approved':
        return 'text-green-400 bg-green-950/50 border-green-800';
      case 'Rejected':
        return 'text-red-400 bg-red-950/50 border-red-800';
      case 'Under Review':
        return 'text-amber-400 bg-amber-950/50 border-amber-800';
      case 'Pending Review':
        default:
        return 'text-slate-400 bg-slate-900 border-slate-700';
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-white p-8 space-y-8">
      {/* Header */}
      <div className="border-b border-slate-800 pb-5 space-y-1">
        <h1 className="text-3xl font-bold tracking-tight text-white">
          Bank Officer Dashboard
        </h1>
        <p className="text-sm text-slate-400">
          Review and manage commercial loan applications.
        </p>
      </div>

      {/* Table Section */}
      <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden shadow-lg">
        <div className="p-6 border-b border-slate-800">
          <h2 className="text-lg font-bold text-white">Loan Applications</h2>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse text-sm">
            <thead>
              <tr className="bg-slate-950/50 text-slate-400 border-b border-slate-800">
                <th className="px-6 py-4 font-semibold">Application ID</th>
                <th className="px-6 py-4 font-semibold">Company Name</th>
                <th className="px-6 py-4 font-semibold">Loan Amount</th>
                <th className="px-6 py-4 font-semibold">Application Date</th>
                <th className="px-6 py-4 font-semibold">Status</th>
                <th className="px-6 py-4 font-semibold text-right">Action</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/60">
              {sampleApplications.map((app) => (
                <tr key={app.id} className="hover:bg-slate-850/40 transition-colors">
                  <td className="px-6 py-4 font-medium text-slate-300">{app.id}</td>
                  <td className="px-6 py-4 text-white font-medium">{app.companyName}</td>
                  <td className="px-6 py-4 text-slate-300">{app.loanAmount}</td>
                  <td className="px-6 py-4 text-slate-400">{app.applicationDate}</td>
                  <td className="px-6 py-4">
                    <span
                      className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-semibold border ${getStatusBadgeClass(
                        app.status
                      )}`}
                    >
                      {app.status}
                    </span>
                  </td>
                  <td className="px-6 py-4 text-right">
                    <button
                      type="button"
                      onClick={() => navigate(`/bank/application/${app.id}`)}
                      className="inline-flex items-center justify-center px-3 py-1.5 text-xs font-semibold text-white bg-indigo-600 hover:bg-indigo-500 rounded-lg transition-colors cursor-pointer"
                    >
                      View Application
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
