import { useParams, useNavigate } from 'react-router-dom';

const requiredDocuments = [
  'Master Company Profile',
  'Commercial Loan Application',
  'Balance Sheet',
  'Profit & Loss Statement',
  'Cash Flow Statement',
  'Account Statement',
  'KYC Pack',
];

export default function BankDocumentReview() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();

  return (
    <div className="min-h-screen bg-slate-950 text-white p-8 space-y-8">
      {/* Header & Navigation */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 border-b border-slate-800 pb-5">
        <div className="space-y-1">
          <h1 className="text-3xl font-bold tracking-tight text-white">
            Document Review
          </h1>
          <p className="text-sm text-slate-400">
            Application ID: <span className="font-semibold text-slate-200">{id || '--'}</span>
          </p>
        </div>
        <button
          type="button"
          onClick={() => navigate(`/bank/application/${id}`)}
          className="inline-flex items-center justify-center px-4 py-2 text-sm font-semibold text-white bg-slate-800 hover:bg-slate-700 border border-slate-700 rounded-lg transition-colors cursor-pointer self-start sm:self-auto"
        >
          Back to Application Details
        </button>
      </div>

      {/* Main Review Section */}
      <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden shadow-lg">
        <div className="p-6 border-b border-slate-800">
          <h2 className="text-lg font-bold text-white">Application Documents</h2>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse text-sm">
            <thead>
              <tr className="bg-slate-950/50 text-slate-400 border-b border-slate-800">
                <th className="px-6 py-4 font-semibold">Document Name</th>
                <th className="px-6 py-4 font-semibold">Upload Status</th>
                <th className="px-6 py-4 font-semibold">Review Status</th>
                <th className="px-6 py-4 font-semibold text-right">Action</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/60">
              {requiredDocuments.map((doc, idx) => (
                <tr key={idx} className="hover:bg-slate-850/40 transition-colors">
                  <td className="px-6 py-4 font-semibold text-slate-200">{doc}</td>
                  <td className="px-6 py-4">
                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-semibold border text-green-400 bg-green-950/50 border-green-800">
                      Uploaded
                    </span>
                  </td>
                  <td className="px-6 py-4">
                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-semibold border text-slate-400 bg-slate-900 border-slate-700">
                      Pending Review
                    </span>
                  </td>
                  <td className="px-6 py-4 text-right">
                    <button
                      type="button"
                      disabled
                      className="inline-flex items-center justify-center px-3 py-1.5 text-xs font-semibold text-slate-400 bg-slate-800 border border-slate-700 rounded-lg cursor-not-allowed"
                    >
                      View
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Review Summary */}
      <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4">
        <h2 className="text-xl font-bold text-white border-b border-slate-800 pb-3">
          Review Summary
        </h2>
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-6 max-w-lg">
          <div className="space-y-1">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider block">
              Total Documents
            </span>
            <span className="text-lg font-bold text-slate-200">7</span>
          </div>
          <div className="space-y-1">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider block">
              Reviewed
            </span>
            <span className="text-lg font-bold text-green-400">0</span>
          </div>
          <div className="space-y-1">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider block">
              Pending
            </span>
            <span className="text-lg font-bold text-amber-400">7</span>
          </div>
        </div>
      </div>

      {/* Action Footer */}
      <div className="pt-4">
        <button
          type="button"
          onClick={() => navigate(`/bank/application/${id}/summary`)}
          className="inline-flex items-center justify-center px-5 py-2.5 text-sm font-semibold text-white bg-indigo-600 hover:bg-indigo-500 rounded-lg transition-colors cursor-pointer"
        >
          Continue to AI Summary
        </button>
      </div>
    </div>
  );
}
