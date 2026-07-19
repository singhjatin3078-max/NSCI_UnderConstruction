import React from 'react';
import { Link, useNavigate } from 'react-router-dom';

export default function CompanyRegistration() {
  const navigate = useNavigate();

  const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    navigate('/customer/dashboard');
  };

  return (
    <div className="flex min-h-screen items-center justify-center bg-slate-950 text-white px-4 py-12">
      <div className="w-full max-w-2xl bg-slate-900 border border-slate-800 rounded-xl p-8 space-y-6 shadow-xl">
        <div className="text-center space-y-2">
          <h1 className="text-3xl font-bold tracking-tight text-white">
            Company Registration
          </h1>
          <p className="text-sm text-slate-400">
            Create your company account to apply for commercial loans.
          </p>
        </div>

        <form onSubmit={handleSubmit} className="space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="space-y-2">
              <label className="text-sm font-medium text-slate-300 block">
                Company Name
              </label>
              <input
                type="text"
                required
                className="w-full bg-slate-950 border border-slate-800 rounded-lg px-4 py-2.5 text-sm text-white placeholder-slate-600 focus:outline-none focus:border-indigo-500 transition-colors"
                placeholder="Acme Corp"
              />
            </div>

            <div className="space-y-2">
              <label className="text-sm font-medium text-slate-300 block">
                Company Email
              </label>
              <input
                type="email"
                required
                className="w-full bg-slate-950 border border-slate-800 rounded-lg px-4 py-2.5 text-sm text-white placeholder-slate-600 focus:outline-none focus:border-indigo-500 transition-colors"
                placeholder="contact@acme.com"
              />
            </div>

            <div className="space-y-2">
              <label className="text-sm font-medium text-slate-300 block">
                Mobile Number
              </label>
              <input
                type="tel"
                required
                className="w-full bg-slate-950 border border-slate-800 rounded-lg px-4 py-2.5 text-sm text-white placeholder-slate-600 focus:outline-none focus:border-indigo-500 transition-colors"
                placeholder="+1 (555) 000-0000"
              />
            </div>

            <div className="space-y-2">
              <label className="text-sm font-medium text-slate-300 block">
                CIN (Corporate Identification Number)
              </label>
              <input
                type="text"
                required
                className="w-full bg-slate-950 border border-slate-800 rounded-lg px-4 py-2.5 text-sm text-white placeholder-slate-600 focus:outline-none focus:border-indigo-500 transition-colors"
                placeholder="U12345MH2023PTC123456"
              />
            </div>

            <div className="space-y-2">
              <label className="text-sm font-medium text-slate-300 block">
                GST Number
              </label>
              <input
                type="text"
                required
                className="w-full bg-slate-950 border border-slate-800 rounded-lg px-4 py-2.5 text-sm text-white placeholder-slate-600 focus:outline-none focus:border-indigo-500 transition-colors"
                placeholder="27AAAAA0000A1Z5"
              />
            </div>

            <div className="space-y-2">
              <label className="text-sm font-medium text-slate-300 block">
                PAN Number
              </label>
              <input
                type="text"
                required
                className="w-full bg-slate-950 border border-slate-800 rounded-lg px-4 py-2.5 text-sm text-white placeholder-slate-600 focus:outline-none focus:border-indigo-500 transition-colors"
                placeholder="ABCDE1234F"
              />
            </div>

            <div className="space-y-2">
              <label className="text-sm font-medium text-slate-300 block">
                Password
              </label>
              <input
                type="password"
                required
                className="w-full bg-slate-950 border border-slate-800 rounded-lg px-4 py-2.5 text-sm text-white placeholder-slate-600 focus:outline-none focus:border-indigo-500 transition-colors"
                placeholder="••••••••"
              />
            </div>

            <div className="space-y-2">
              <label className="text-sm font-medium text-slate-300 block">
                Confirm Password
              </label>
              <input
                type="password"
                required
                className="w-full bg-slate-950 border border-slate-800 rounded-lg px-4 py-2.5 text-sm text-white placeholder-slate-600 focus:outline-none focus:border-indigo-500 transition-colors"
                placeholder="••••••••"
              />
            </div>
          </div>

          <button
            type="submit"
            className="w-full inline-flex items-center justify-center px-4 py-2.5 text-sm font-semibold text-white bg-indigo-600 hover:bg-indigo-500 rounded-lg transition-colors shadow-sm duration-200 cursor-pointer"
          >
            Create Account
          </button>
        </form>

        <div className="text-center text-sm pt-2">
          <span className="text-slate-400">Already have an account? </span>
          <Link
            to="/login/customer"
            className="text-indigo-400 hover:text-indigo-350 transition-colors font-medium"
          >
            Login
          </Link>
        </div>
      </div>
    </div>
  );
}
