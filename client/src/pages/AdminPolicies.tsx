import { useNavigate } from 'react-router-dom';
import StatusBadge from '../components/common/StatusBadge';
import SectionCard from '../components/common/SectionCard';
import EmptyState from '../components/common/EmptyState';
import SecondaryButton from '../components/common/SecondaryButton';

const policies = [
  'Credit Policy',
  'AML Policy',
  'KYC SOP',
  'Collateral Valuation Policy',
  'Commercial Credit Risk Rating Policy',
];

export default function AdminPolicies() {
  const navigate = useNavigate();

  return (
    <div className="min-h-screen bg-slate-950 text-white p-8 space-y-8 max-w-4xl mx-auto">
      {/* Header */}
      <div className="border-b border-slate-800 pb-5 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div className="space-y-1">
          <h1 className="text-3xl font-bold tracking-tight text-white">
            Policy Management
          </h1>
          <p className="text-sm text-slate-400">
            Manage banking policy documents used during loan underwriting.
          </p>
        </div>
        <SecondaryButton
          text="Back to Admin Dashboard"
          onClick={() => navigate('/admin/dashboard')}
          className="self-start sm:self-auto"
        />
      </div>

      {/* Grid of Policy Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {policies.map((policy, idx) => (
          <div
            key={idx}
            className="bg-slate-900 border border-slate-800 rounded-xl p-5 flex flex-col justify-between space-y-5"
          >
            <div className="space-y-3">
              <h3 className="text-base font-bold text-slate-200">{policy}</h3>
              <div className="flex items-center gap-2 text-xs">
                <span className="text-slate-500 font-medium">Status:</span>
                <StatusBadge status="Not Uploaded" />
              </div>
            </div>

            {/* Action Buttons */}
            <div className="flex items-center gap-2 pt-2 border-t border-slate-850">
              <button
                type="button"
                className="flex-1 inline-flex items-center justify-center px-3 py-1.5 text-xs font-semibold text-white bg-indigo-600 hover:bg-indigo-500 rounded-lg transition-colors cursor-pointer"
              >
                Upload
              </button>
              <button
                type="button"
                className="flex-1 inline-flex items-center justify-center px-3 py-1.5 text-xs font-semibold text-slate-400 hover:text-white bg-slate-950 hover:bg-slate-850 border border-slate-850 rounded-lg transition-colors cursor-pointer"
              >
                Replace
              </button>
              <button
                type="button"
                className="flex-1 inline-flex items-center justify-center px-3 py-1.5 text-xs font-semibold text-slate-400 hover:text-white bg-slate-950 hover:bg-slate-850 border border-slate-850 rounded-lg transition-colors cursor-pointer"
              >
                View
              </button>
            </div>
          </div>
        ))}
      </div>

      {/* SECTION: Policy Version History */}
      <SectionCard title="Policy Version History">
        <EmptyState
          heading="No policy versions available."
          description="Versions will appear here once policy documents are uploaded."
        />
      </SectionCard>
    </div>
  );
}
