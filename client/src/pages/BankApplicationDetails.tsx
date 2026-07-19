import { useParams, useNavigate } from 'react-router-dom';

interface ApplicationDetail {
  companyName: string;
  industry: string;
  loanAmount: string;
  loanPurpose: string;
  applicationDate: string;
  status: string;
}

const appDetailsMap: Record<string, ApplicationDetail> = {
  'APP-2026-001': {
    companyName: 'Acme Industrial Corp',
    industry: 'Manufacturing',
    loanAmount: '$5,000,000',
    loanPurpose: 'Factory Expansion',
    applicationDate: '2026-07-01',
    status: 'Pending Review',
  },
  'APP-2026-002': {
    companyName: 'Global Logistics Solutions',
    industry: 'Logistics',
    loanAmount: '$2,500,000',
    loanPurpose: 'Fleet Acquisition',
    applicationDate: '2026-07-03',
    status: 'Under Review',
  },
  'APP-2026-003': {
    companyName: 'Apex BioTech Labs',
    industry: 'BioTech',
    loanAmount: '$8,200,000',
    loanPurpose: 'Research Facility',
    applicationDate: '2026-07-05',
    status: 'Approved',
  },
  'APP-2026-004': {
    companyName: 'Vortex Retail Chain',
    industry: 'Retail',
    loanAmount: '$1,200,000',
    loanPurpose: 'Inventory Purchase',
    applicationDate: '2026-07-08',
    status: 'Rejected',
  },
  'APP-2026-005': {
    companyName: 'Horizon Renewable Energy',
    industry: 'Energy',
    loanAmount: '$12,000,000',
    loanPurpose: 'Solar Plant Construction',
    applicationDate: '2026-07-10',
    status: 'Pending Review',
  },
};

const defaultDetail: ApplicationDetail = {
  companyName: 'Sample Company Inc',
  industry: 'Technology',
  loanAmount: '$1,000,000',
  loanPurpose: 'Working Capital',
  applicationDate: '2026-07-12',
  status: 'Pending Review',
};

const requiredDocuments = [
  'Master Company Profile',
  'Commercial Loan Application',
  'Balance Sheet',
  'Profit & Loss Statement',
  'Cash Flow Statement',
  'Account Statement',
  'KYC Pack',
];

export default function BankApplicationDetails() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();

  const details = (id && appDetailsMap[id]) || defaultDetail;

  return (
    <div className="min-h-screen bg-slate-950 text-white p-8 space-y-8">
      {/* Top Action & Navigation */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 border-b border-slate-800 pb-5">
        <div className="space-y-1">
          <h1 className="text-3xl font-bold tracking-tight text-white">
            Loan Application Details
          </h1>
          <p className="text-sm text-slate-400">
            Application ID: <span className="font-semibold text-slate-200">{id || '--'}</span>
          </p>
        </div>
        <button
          type="button"
          onClick={() => navigate('/bank/dashboard')}
          className="inline-flex items-center justify-center px-4 py-2 text-sm font-semibold text-white bg-slate-800 hover:bg-slate-700 border border-slate-700 rounded-lg transition-colors cursor-pointer self-start sm:self-auto"
        >
          Back to Applications
        </button>
      </div>

      {/* Main Grid Layout */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Left Columns - Company Info, Docs, AI Summary */}
        <div className="lg:col-span-2 space-y-8">
          {/* SECTION 1: Company Information */}
          <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4">
            <h2 className="text-xl font-bold text-white border-b border-slate-800 pb-3">
              Company Information
            </h2>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
              <div className="space-y-1">
                <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider block">
                  Company Name
                </span>
                <span className="text-sm font-bold text-slate-200">{details.companyName}</span>
              </div>
              <div className="space-y-1">
                <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider block">
                  Industry
                </span>
                <span className="text-sm font-bold text-slate-200">{details.industry}</span>
              </div>
              <div className="space-y-1">
                <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider block">
                  Loan Amount
                </span>
                <span className="text-sm font-bold text-slate-200">{details.loanAmount}</span>
              </div>
              <div className="space-y-1">
                <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider block">
                  Loan Purpose
                </span>
                <span className="text-sm font-bold text-slate-200">{details.loanPurpose}</span>
              </div>
              <div className="space-y-1">
                <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider block">
                  Application Date
                </span>
                <span className="text-sm font-bold text-slate-200">{details.applicationDate}</span>
              </div>
              <div className="space-y-1">
                <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider block">
                  Current Status
                </span>
                <span className="text-sm font-bold text-indigo-400">{details.status}</span>
              </div>
            </div>
          </div>

          {/* SECTION 2: Uploaded Documents */}
          <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4">
            <h2 className="text-xl font-bold text-white border-b border-slate-800 pb-3">
              Uploaded Documents
            </h2>
            <div className="divide-y divide-slate-800">
              {requiredDocuments.map((doc, idx) => (
                <div key={idx} className="flex items-center justify-between py-4 first:pt-0 last:pb-0">
                  <div className="space-y-1">
                    <p className="text-sm font-semibold text-slate-200">{doc}</p>
                    <p className="text-xs">
                      Status: <span className="text-green-400 font-semibold">Uploaded</span>
                    </p>
                  </div>
                  <button
                    type="button"
                    onClick={() => navigate(`/bank/application/${id}/review`)}
                    className="inline-flex items-center justify-center px-3 py-1.5 text-xs font-semibold text-slate-300 bg-slate-800 hover:bg-slate-750 border border-slate-700 rounded-lg transition-colors cursor-pointer"
                  >
                    View
                  </button>
                </div>
              ))}
            </div>
          </div>

          {/* SECTION 3: AI Underwriting Summary */}
          <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4">
            <h2 className="text-xl font-bold text-white border-b border-slate-800 pb-3">
              AI Underwriting Summary
            </h2>
            <div className="p-4 bg-slate-950/40 border border-slate-850 rounded-lg">
              <p className="text-sm text-slate-400 leading-relaxed">
                The AI-generated underwriting summary will be displayed here after document analysis.
              </p>
            </div>
          </div>
        </div>

        {/* Right Column - Feedback & Decisions */}
        <div className="space-y-8">
          {/* SECTION 4: Officer Feedback */}
          <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4">
            <h2 className="text-xl font-bold text-white border-b border-slate-800 pb-3">
              Officer Feedback
            </h2>
            <div className="space-y-4">
              <textarea
                rows={5}
                placeholder="Write your observations here..."
                className="w-full text-sm bg-slate-950 border border-slate-800 rounded-lg p-3 text-white focus:outline-none focus:border-indigo-500 placeholder-slate-600 resize-y"
              />
              <button
                type="button"
                className="w-full inline-flex items-center justify-center px-4 py-2.5 text-sm font-semibold text-slate-300 bg-slate-850 hover:bg-slate-800 border border-slate-750 rounded-lg transition-colors cursor-pointer"
              >
                Save Feedback
              </button>
            </div>
          </div>

          {/* SECTION 5: Final Decision */}
          <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4">
            <h2 className="text-xl font-bold text-white border-b border-slate-800 pb-3">
              Final Decision
            </h2>
            <div className="flex flex-col gap-3">
              <button
                type="button"
                className="w-full inline-flex items-center justify-center px-4 py-2.5 text-sm font-semibold text-white bg-green-600 hover:bg-green-500 rounded-lg transition-colors cursor-pointer"
              >
                Approve Loan
              </button>
              <button
                type="button"
                className="w-full inline-flex items-center justify-center px-4 py-2.5 text-sm font-semibold text-white bg-red-600 hover:bg-red-500 rounded-lg transition-colors cursor-pointer"
              >
                Reject Loan
              </button>
              <button
                type="button"
                className="w-full inline-flex items-center justify-center px-4 py-2.5 text-sm font-semibold text-slate-350 bg-slate-800 hover:bg-slate-750 border border-slate-700 rounded-lg transition-colors cursor-pointer"
              >
                Request Additional Documents
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
