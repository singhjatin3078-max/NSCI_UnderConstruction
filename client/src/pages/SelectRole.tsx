import { Link } from 'react-router-dom';

export default function SelectRole() {
  const roles = [
    {
      title: 'Bank Officer',
      description: 'Review commercial loan applications, monitor AI analysis and approve or reject loans.',
      path: '/login/bank',
    },
    {
      title: 'Company (Customer)',
      description: 'Upload required documents, track application status and receive bank feedback.',
      path: '/login/customer',
    },
    {
      title: 'Administrator',
      description: 'Manage bank policies, datasets and AI platform configuration.',
      path: '/login/admin',
    },
  ];

  return (
    <div className="flex min-h-screen flex-col items-center justify-center bg-slate-950 text-white px-4 py-12">
      <div className="max-w-5xl w-full text-center space-y-12">
        <div className="space-y-4">
          <h1 className="text-4xl md:text-5xl font-bold tracking-tight text-white">
            Select Your Role
          </h1>
          <p className="text-lg text-slate-400 max-w-2xl mx-auto">
            Choose how you want to access the AI Commercial Loan Underwriting System.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 text-left">
          {roles.map((role, idx) => (
            <div
              key={idx}
              className="flex flex-col justify-between p-6 bg-slate-900 border border-slate-800 rounded-xl hover:border-indigo-500/50 transition-colors duration-200"
            >
              <div className="space-y-4">
                <h2 className="text-2xl font-bold text-white">
                  {role.title}
                </h2>
                <p className="text-slate-400 text-sm leading-relaxed">
                  {role.description}
                </p>
              </div>
              <div className="pt-6">
                <Link
                  to={role.path}
                  className="w-full inline-flex items-center justify-center px-4 py-2.5 text-sm font-semibold text-white bg-indigo-600 hover:bg-indigo-500 rounded-lg transition-colors shadow-sm duration-200"
                >
                  Continue
                </Link>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
