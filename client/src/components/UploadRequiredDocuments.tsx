import PageHeader from './common/PageHeader';
import StatusBadge from './common/StatusBadge';
import SectionCard from './common/SectionCard';

interface DocumentInfo {
  name: string;
  description: string;
}

const documents: DocumentInfo[] = [
  {
    name: 'Master Company Profile',
    description: 'Contains company overview, directors, business activities and incorporation details.',
  },
  {
    name: 'Commercial Loan Application',
    description: 'Official loan application form submitted to the bank.',
  },
  {
    name: 'Balance Sheet',
    description: 'Latest audited balance sheet.',
  },
  {
    name: 'Profit & Loss Statement',
    description: 'Latest audited profit and loss statement.',
  },
  {
    name: 'Cash Flow Statement',
    description: 'Latest cash flow statement.',
  },
  {
    name: 'Account Statement',
    description: 'Latest six months bank account statement.',
  },
  {
    name: 'KYC Pack',
    description: 'PAN, GST, CIN, Aadhaar/Passport/Driving License and other company KYC documents.',
  },
];

export default function UploadRequiredDocuments() {
  return (
    <div className="space-y-8">
      {/* Title & Subtitle */}
      <PageHeader
        title="Upload Required Documents"
        subtitle="Upload all mandatory documents required for commercial loan underwriting."
      />

      {/* Grid of 7 Document Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {documents.map((doc, idx) => (
          <div
            key={idx}
            className="bg-slate-900 border border-slate-800 rounded-xl p-6 flex flex-col justify-between space-y-4"
          >
            <div className="space-y-2">
              <h3 className="text-lg font-bold text-white">{doc.name}</h3>
              <p className="text-sm text-slate-400 leading-relaxed">{doc.description}</p>
            </div>
            <div className="flex items-center justify-between pt-4 border-t border-slate-800/60">
              <div className="space-y-0.5">
                <span className="text-[10px] text-slate-500 uppercase tracking-wider block">
                  Status
                </span>
                <StatusBadge status="Not Uploaded" />
              </div>
              <button
                type="button"
                disabled
                className="inline-flex items-center justify-center px-4 py-2 text-xs font-semibold text-slate-400 bg-slate-800 border border-slate-700 rounded-lg cursor-not-allowed"
              >
                Upload
              </button>
            </div>
          </div>
        ))}
      </div>

      {/* Application Readiness Section */}
      <SectionCard title="Application Readiness">
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-6 max-w-lg">
          <div className="space-y-1">
            <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider block">
              Required Documents
            </span>
            <span className="text-lg font-bold text-slate-200">0 / 7 Uploaded</span>
          </div>
          <div className="space-y-1">
            <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider block">
              Application Status
            </span>
            <span className="text-lg font-bold text-red-400">Incomplete</span>
          </div>
        </div>
        <button
          type="button"
          disabled
          className="w-full sm:w-auto inline-flex items-center justify-center px-5 py-2.5 text-sm font-semibold text-slate-500 bg-slate-800 border border-slate-750 rounded-lg cursor-not-allowed"
        >
          Submit for AI Analysis
        </button>
      </SectionCard>
    </div>
  );
}
