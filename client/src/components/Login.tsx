import React from 'react';
import { Link, useNavigate } from 'react-router-dom';

interface LoginProps {
  role: 'bank' | 'customer' | 'admin';
}

export default function Login({ role }: LoginProps) {
  const navigate = useNavigate();

  const getTitle = () => {
    switch (role) {
      case 'bank':
        return 'Bank Officer Login';
      case 'customer':
        return 'Company Login';
      case 'admin':
        return 'Administrator Login';
      default:
        return 'Login';
    }
  };

  const getDashboardPath = () => {
    switch (role) {
      case 'bank':
        return '/bank/dashboard';
      case 'customer':
        return '/customer/dashboard';
      case 'admin':
        return '/admin/dashboard';
      default:
        return '/';
    }
  };

  const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    navigate(getDashboardPath());
  };

  return (
    <div className="flex min-h-screen items-center justify-center bg-slate-950 text-white px-4">
      <div className="w-full max-w-md bg-slate-900 border border-slate-800 rounded-xl p-8 space-y-6 shadow-xl">
        <div className="text-center space-y-2">
          <h1 className="text-2xl font-bold tracking-tight text-white">
            {getTitle()}
          </h1>
        </div>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="space-y-2">
            <label className="text-sm font-medium text-slate-300 block">
              Email Address
            </label>
            <input
              type="email"
              required
              className="w-full bg-slate-950 border border-slate-800 rounded-lg px-4 py-2.5 text-sm text-white placeholder-slate-600 focus:outline-none focus:border-indigo-500 transition-colors"
              placeholder="name@company.com"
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

          <button
            type="submit"
            className="w-full inline-flex items-center justify-center px-4 py-2.5 text-sm font-semibold text-white bg-indigo-600 hover:bg-indigo-500 rounded-lg transition-colors shadow-sm duration-200 cursor-pointer"
          >
            Login
          </button>
        </form>

        <div className="flex flex-col items-center justify-center space-y-3 pt-2 text-sm">
          {role === 'customer' && (
            <Link
              to="/register/customer"
              className="text-indigo-400 hover:text-indigo-350 transition-colors"
            >
              Create Company Account
            </Link>
          )}
          <Link
            to="/select-role"
            className="text-slate-400 hover:text-slate-300 transition-colors"
          >
            Back to Role Selection
          </Link>
        </div>
      </div>
    </div>
  );
}
