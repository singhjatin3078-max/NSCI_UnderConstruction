import { useParams, useNavigate } from 'react-router-dom';
import { useState } from 'react';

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

export default function BankApplicationDecision() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [selectedDecision, setSelectedDecision] = useState<string>('');
  const [showToast, setShowToast] = useState<boolean>(false);

  const details = (id && appDetailsMap[id]) || defaultDetail;

  const handleConfirmDecision = () => {
    setShowToast(true);
    setTimeout(() => {
      setShowToast(false);
    }, 4000);
  };

  return (
    <div className="min-h-screen bg-slate-950 text-white p-8 space-y-8 max-w-3xl mx-auto relative">
      {/* Toast Notification */}
      {showToast && (
        <div className="fixed top-5 right-5 z-50 bg-slate-900 border border-green-500/35 text-white px-5 py-4 rounded-xl shadow-2xl flex items-center gap-3 animate-in fade-in slide-in-from-top-4 duration-300">
          <div className="w-2.5 h-2.5 rounded-full bg-green-500" />
          <div className="space-y-0.5">
            <p className="text-sm font-bold">Decision Confirmed</p>
            <p className="text-xs text-slate-400">The final loan decision has been recorded successfully.</p>
          </div>
        </div>
      )}

      {/* Header */}
      <div className="border-b border-slate-800 pb-5 space-y-1">
        <h1 className="text-3xl font-bold tracking-tight text-white">
          Final Loan Decision
        </h1>
        <p className="text-sm text-slate-400">
          Review the final decision before notifying the company.
        </p>
        <p className="text-xs text-slate-500 pt-1">
          Application ID: <span className="font-semibold text-slate-300">{id || '--'}</span>
        </p>
      </div>

      {/* SECTION 1: Application Summary */}
      <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4">
        <h2 className="text-xl font-bold text-white border-b border-slate-805 pb-2">
          Application Summary
        </h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
          <div className="space-y-1">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider block">
              Application ID
            </span>
            <span className="text-sm font-bold text-slate-200">{id || '--'}</span>
          </div>
          <div className="space-y-1">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider block">
              Company Name
            </span>
            <span className="text-sm font-bold text-slate-200">{details.companyName}</span>
          </div>
          <div className="space-y-1">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider block">
              Loan Amount
            </span>
            <span className="text-sm font-bold text-slate-200">{details.loanAmount}</span>
          </div>
          <div className="space-y-1">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider block">
              Current Status
            </span>
            <span className="text-sm font-bold text-indigo-400">{details.status}</span>
          </div>
        </div>
      </div>

      {/* SECTION 2: Officer Decision */}
      <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4">
        <h2 className="text-xl font-bold text-white border-b border-slate-805 pb-2">
          Officer Decision
        </h2>
        <div className="grid grid-cols-1 gap-4">
          {/* Card 1: Approve Loan */}
          <div
            onClick={() => setSelectedDecision('approve')}
            className={`p-4 border rounded-xl cursor-pointer transition-all duration-200 ${
              selectedDecision === 'approve'
                ? 'bg-green-950/20 border-green-500 shadow-lg shadow-green-950/10'
                : 'bg-slate-950/40 border-slate-800 hover:border-slate-700'
            }`}
          >
            <div className="flex items-start gap-3">
              <input
                type="radio"
                name="officer_decision"
                value="approve"
                checked={selectedDecision === 'approve'}
                onChange={() => setSelectedDecision('approve')}
                className="mt-1 w-4 h-4 text-green-600 bg-slate-950 border-slate-800 focus:ring-green-500 focus:ring-offset-slate-900"
              />
              <div className="space-y-0.5">
                <p className="text-sm font-bold text-slate-200">Approve Loan</p>
                <p className="text-xs text-slate-400">The application satisfies all required conditions.</p>
              </div>
            </div>
          </div>

          {/* Card 2: Reject Loan */}
          <div
            onClick={() => setSelectedDecision('reject')}
            className={`p-4 border rounded-xl cursor-pointer transition-all duration-200 ${
              selectedDecision === 'reject'
                ? 'bg-red-950/20 border-red-500 shadow-lg shadow-red-950/10'
                : 'bg-slate-950/40 border-slate-800 hover:border-slate-700'
            }`}
          >
            <div className="flex items-start gap-3">
              <input
                type="radio"
                name="officer_decision"
                value="reject"
                checked={selectedDecision === 'reject'}
                onChange={() => setSelectedDecision('reject')}
                className="mt-1 w-4 h-4 text-red-600 bg-slate-950 border-slate-800 focus:ring-red-500 focus:ring-offset-slate-900"
              />
              <div className="space-y-0.5">
                <p className="text-sm font-bold text-slate-200">Reject Loan</p>
                <p className="text-xs text-slate-400">The application does not satisfy the underwriting requirements.</p>
              </div>
            </div>
          </div>

          {/* Card 3: Request Additional Documents */}
          <div
            onClick={() => setSelectedDecision('request')}
            className={`p-4 border rounded-xl cursor-pointer transition-all duration-200 ${
              selectedDecision === 'request'
                ? 'bg-indigo-950/20 border-indigo-500 shadow-lg shadow-indigo-950/10'
                : 'bg-slate-950/40 border-slate-800 hover:border-slate-700'
            }`}
          >
            <div className="flex items-start gap-3">
              <input
                type="radio"
                name="officer_decision"
                value="request"
                checked={selectedDecision === 'request'}
                onChange={() => setSelectedDecision('request')}
                className="mt-1 w-4 h-4 text-indigo-600 bg-slate-950 border-slate-800 focus:ring-indigo-500 focus:ring-offset-slate-900"
              />
              <div className="space-y-0.5">
                <p className="text-sm font-bold text-slate-200">Request Additional Documents</p>
                <p className="text-xs text-slate-400">More information is required before taking a final decision.</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* SECTION 3: Decision Summary */}
      <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4">
        <h2 className="text-xl font-bold text-white border-b border-slate-805 pb-2">
          Decision Summary
        </h2>
        <div className="p-4 bg-slate-950/40 border border-slate-850 rounded-lg">
          <p className="text-sm text-slate-400 leading-relaxed">
            The final decision summary will be generated after the officer confirms the decision.
          </p>
        </div>
      </div>

      {/* SECTION 4: Customer Notification */}
      <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4">
        <h2 className="text-xl font-bold text-white border-b border-slate-805 pb-2">
          Customer Notification
        </h2>
        <div className="p-4 bg-slate-950/40 border border-slate-850 rounded-lg">
          <p className="text-sm text-slate-400 leading-relaxed">
            The customer will receive the final decision and officer feedback through email.
          </p>
        </div>
      </div>

      {/* Footer Navigation Buttons */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 pt-4 border-t border-slate-800">
        <button
          type="button"
          onClick={() => navigate(`/bank/application/${id}/feedback`)}
          className="inline-flex items-center justify-center px-4 py-2.5 text-sm font-semibold text-slate-400 hover:text-white bg-slate-950 border border-slate-850 rounded-lg transition-colors cursor-pointer self-start sm:self-auto"
        >
          Back to Officer Feedback
        </button>
        <button
          type="button"
          onClick={handleConfirmDecision}
          className="inline-flex items-center justify-center px-5 py-2.5 text-sm font-semibold text-white bg-indigo-600 hover:bg-indigo-500 rounded-lg transition-colors cursor-pointer self-stretch sm:self-auto"
        >
          Confirm Decision
        </button>
      </div>
    </div>
  );
}
