import { useNavigate } from 'react-router-dom';

interface Stage {
  id: number;
  name: string;
}

const stages: Stage[] = [
  { id: 1, name: 'Documents Uploaded' },
  { id: 2, name: 'AI Document Processing' },
  { id: 3, name: 'Financial Analysis' },
  { id: 4, name: 'Rule Evaluation' },
  { id: 5, name: 'Bank Officer Review' },
  { id: 6, name: 'Final Decision' },
];

export default function ApplicationStatusView() {
  const navigate = useNavigate();

  return (
    <div className="space-y-8">
      {/* Title & Subtitle */}
      <div className="border-b border-slate-800 pb-5 space-y-1">
        <h1 className="text-3xl font-bold tracking-tight text-white">
          Application Status
        </h1>
        <p className="text-sm text-slate-400">
          Track the progress of your commercial loan application.
        </p>
      </div>

      {/* Timeline & Details Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Vertical Timeline */}
        <div className="lg:col-span-2 bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-6">
          <h2 className="text-xl font-bold text-white border-b border-slate-800 pb-3">
            Workflow Progress
          </h2>
          <div className="relative pl-8 space-y-8">
            {/* Vertical Line */}
            <div className="absolute left-[15px] top-2 bottom-2 w-0.5 bg-slate-850" />

            {stages.map((stage, idx) => {
              const isActive = stage.id === 1;
              return (
                <div key={idx} className="relative flex items-start space-x-4">
                  {/* Stage Dot Indicator */}
                  <div
                    className={`absolute -left-[25px] mt-1.5 w-4 h-4 rounded-full border-2 flex items-center justify-center ${
                      isActive
                        ? 'bg-indigo-600 border-indigo-600 shadow-[0_0_8px_rgba(99,102,241,0.5)]'
                        : 'bg-slate-950 border-slate-800'
                    }`}
                  />
                  <div className="space-y-1">
                    <p
                      className={`text-sm font-semibold ${
                        isActive ? 'text-white' : 'text-slate-500'
                      }`}
                    >
                      {stage.name}
                    </p>
                    <span className="text-xs text-slate-600">
                      {isActive ? 'Active' : 'Pending'}
                    </span>
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        {/* Status & Application Details Sidebar */}
        <div className="space-y-6">
          {/* Current Status Card */}
          <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-3">
            <h3 className="text-sm font-semibold text-slate-400 uppercase tracking-wider">
              Current Status
            </h3>
            <div className="space-y-1">
              <span className="text-xs text-slate-500 block">Status:</span>
              <p className="text-sm font-medium text-slate-200">
                Waiting for document submission.
              </p>
            </div>
          </div>

          {/* Application Details Card */}
          <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4">
            <h3 className="text-sm font-semibold text-slate-400 uppercase tracking-wider border-b border-slate-800 pb-2">
              Application Details
            </h3>
            <div className="space-y-3">
              <div className="flex justify-between text-sm">
                <span className="text-slate-400">Application ID</span>
                <span className="font-semibold text-slate-200">--</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-slate-400">Submitted On</span>
                <span className="font-semibold text-slate-200">--</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-slate-400">Last Updated</span>
                <span className="font-semibold text-slate-200">--</span>
              </div>
              <div className="flex justify-between text-sm pt-2 border-t border-slate-850">
                <span className="text-slate-400">Loan Status</span>
                <span className="font-semibold text-red-400">Not Submitted</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Next Step Section */}
      <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4">
        <h2 className="text-lg font-bold text-white">Next Step</h2>
        <p className="text-sm text-slate-400">
          Upload all required documents to start AI underwriting.
        </p>
        <button
          type="button"
          onClick={() => navigate('/customer/upload-documents')}
          className="inline-flex items-center justify-center px-4 py-2 text-sm font-semibold text-white bg-indigo-600 hover:bg-indigo-500 rounded-lg transition-colors cursor-pointer"
        >
          Go to Upload Documents
        </button>
      </div>
    </div>
  );
}
