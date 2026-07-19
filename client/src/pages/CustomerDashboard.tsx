import { useState, useEffect } from 'react';
import UploadRequiredDocuments from '../components/UploadRequiredDocuments';
import ApplicationStatusView from '../components/ApplicationStatusView';

export default function CustomerDashboard({ defaultTab = 'upload' }: { defaultTab?: 'upload' | 'status' | 'feedback' }) {
  const [activeTab, setActiveTab] = useState<'upload' | 'status' | 'feedback'>(defaultTab);

  useEffect(() => {
    setActiveTab(defaultTab);
  }, [defaultTab]);

  return (
    <div className="p-8 space-y-8 bg-slate-950 min-h-screen text-white">
      {/* Tab 1: Upload Documents (Main Dashboard view) */}
      {activeTab === 'upload' && <UploadRequiredDocuments />}

      {/* Tab 2: Application Status */}
      {activeTab === 'status' && <ApplicationStatusView />}

      {/* Tab 3: Feedback & Notifications */}
      {activeTab === 'feedback' && (
        <div className="space-y-8">
          <div className="border-b border-slate-800 pb-5 space-y-1">
            <h1 className="text-3xl font-bold tracking-tight text-white">Feedback & Notifications</h1>
            <p className="text-sm text-slate-400">Read messages and review updates from the bank.</p>
          </div>
          <div className="flex flex-col items-center justify-center py-20 bg-slate-900 border border-slate-800 rounded-xl">
            <p className="text-lg text-slate-400 font-medium">
              No feedback available.
            </p>
          </div>
        </div>
      )}
    </div>
  );
}
