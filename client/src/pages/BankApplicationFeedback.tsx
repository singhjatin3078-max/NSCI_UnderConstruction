import { useParams, useNavigate } from 'react-router-dom';
import { useState } from 'react';

export default function BankApplicationFeedback() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [recommendation, setRecommendation] = useState<string>('');

  return (
    <div className="min-h-screen bg-slate-950 text-white p-8 space-y-8 max-w-3xl mx-auto">
      {/* Header */}
      <div className="border-b border-slate-800 pb-5 space-y-1">
        <h1 className="text-3xl font-bold tracking-tight text-white">
          Officer Feedback
        </h1>
        <p className="text-sm text-slate-400">
          Review the AI summary and record your underwriting observations.
        </p>
        <p className="text-xs text-slate-500 pt-1">
          Application ID: <span className="font-semibold text-slate-300">{id || '--'}</span>
        </p>
      </div>

      {/* SECTION 1: Officer Remarks */}
      <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4">
        <h2 className="text-xl font-bold text-white border-b border-slate-805 pb-2">
          Officer Remarks
        </h2>
        <div className="space-y-2">
          <label className="text-xs font-semibold text-slate-400 uppercase tracking-wider block">
            Officer Remarks
          </label>
          <textarea
            rows={5}
            placeholder="Write your observations, recommendations and comments regarding this loan application."
            className="w-full text-sm bg-slate-950 border border-slate-800 rounded-lg p-3 text-white focus:outline-none focus:border-indigo-500 placeholder-slate-600 resize-y"
          />
        </div>
      </div>

      {/* SECTION 2: Recommendation */}
      <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4">
        <h2 className="text-xl font-bold text-white border-b border-slate-805 pb-2">
          Recommendation
        </h2>
        <div className="flex flex-col sm:flex-row gap-6">
          <label className="inline-flex items-center space-x-3 cursor-pointer">
            <input
              type="radio"
              name="recommendation"
              value="approve"
              checked={recommendation === 'approve'}
              onChange={() => setRecommendation('approve')}
              className="w-4 h-4 text-indigo-600 bg-slate-950 border-slate-800 focus:ring-indigo-500 focus:ring-offset-slate-900"
            />
            <span className="text-sm text-slate-200 font-semibold">Approve</span>
          </label>
          <label className="inline-flex items-center space-x-3 cursor-pointer">
            <input
              type="radio"
              name="recommendation"
              value="reject"
              checked={recommendation === 'reject'}
              onChange={() => setRecommendation('reject')}
              className="w-4 h-4 text-indigo-600 bg-slate-950 border-slate-800 focus:ring-indigo-500 focus:ring-offset-slate-900"
            />
            <span className="text-sm text-slate-200 font-semibold">Reject</span>
          </label>
          <label className="inline-flex items-center space-x-3 cursor-pointer">
            <input
              type="radio"
              name="recommendation"
              value="request"
              checked={recommendation === 'request'}
              onChange={() => setRecommendation('request')}
              className="w-4 h-4 text-indigo-600 bg-slate-950 border-slate-800 focus:ring-indigo-500 focus:ring-offset-slate-900"
            />
            <span className="text-sm text-slate-200 font-semibold">Request Additional Documents</span>
          </label>
        </div>
      </div>

      {/* SECTION 3: Additional Notes */}
      <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4">
        <h2 className="text-xl font-bold text-white border-b border-slate-805 pb-2">
          Additional Notes
        </h2>
        <div className="space-y-2">
          <label className="text-xs font-semibold text-slate-400 uppercase tracking-wider block">
            Additional Notes
          </label>
          <textarea
            rows={4}
            placeholder="Write additional notes if required."
            className="w-full text-sm bg-slate-950 border border-slate-800 rounded-lg p-3 text-white focus:outline-none focus:border-indigo-500 placeholder-slate-600 resize-y"
          />
        </div>
      </div>

      {/* Action Footer */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 pt-4 border-t border-slate-800">
        <div className="flex items-center gap-4 order-2 sm:order-1">
          <button
            type="button"
            className="inline-flex items-center justify-center px-4 py-2.5 text-sm font-semibold text-slate-300 bg-slate-850 hover:bg-slate-800 border border-slate-750 rounded-lg transition-colors cursor-pointer"
          >
            Save Feedback
          </button>
          <button
            type="button"
            onClick={() => navigate(`/bank/application/${id}/summary`)}
            className="inline-flex items-center justify-center px-4 py-2.5 text-sm font-semibold text-slate-400 hover:text-white bg-slate-950 border border-slate-850 rounded-lg transition-colors cursor-pointer"
          >
            Back to AI Summary
          </button>
        </div>
        <button
          type="button"
          onClick={() => navigate(`/bank/application/${id}/final-decision`)}
          className="inline-flex items-center justify-center px-4 py-2.5 text-sm font-semibold text-white bg-indigo-600 hover:bg-indigo-500 rounded-lg transition-colors cursor-pointer order-1 sm:order-2 self-stretch sm:self-auto"
        >
          Continue to Final Decision
        </button>
      </div>
    </div>
  );
}
