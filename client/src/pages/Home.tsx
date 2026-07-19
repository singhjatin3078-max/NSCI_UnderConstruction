import { Link } from 'react-router-dom';

export default function Home() {
  return (
    <div className="flex min-h-screen flex-col items-center justify-center bg-slate-950 text-white px-4 text-center">
      <div className="max-w-2xl space-y-6">
        <h1 className="text-4xl md:text-5xl lg:text-6xl font-bold tracking-tight text-white">
          AI Commercial Loan Underwriting System
        </h1>
        <p className="text-lg md:text-xl text-slate-400 font-medium">
          This system helps banks automate commercial loan underwriting using AI agents.
        </p>
        <div className="pt-4">
          <Link
            to="/select-role"
            className="inline-flex items-center justify-center px-6 py-3 text-base font-semibold text-white bg-indigo-600 hover:bg-indigo-500 rounded-lg transition-colors shadow-lg hover:shadow-indigo-500/20 duration-200"
          >
            Get Started
          </Link>
        </div>
      </div>
    </div>
  );
}
