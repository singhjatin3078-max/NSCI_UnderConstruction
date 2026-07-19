import { Outlet, NavLink, useNavigate } from 'react-router-dom';

export default function AdminLayout() {
  const navigate = useNavigate();

  const menuItems = [
    { name: 'Dashboard', path: '/admin/dashboard' },
    { name: 'Policy Management', path: '/admin/policies' },
    { name: 'Dataset Management', path: '/admin/datasets' },
    { name: 'User Management', path: '/admin/users' },
    { name: 'System Information', path: '/admin/system' },
  ];

  return (
    <div className="min-h-screen flex flex-col bg-slate-950 text-white font-sans">
      {/* Top Navbar */}
      <header className="h-16 bg-slate-900 border-b border-slate-800 px-6 flex items-center justify-between z-10">
        <div className="flex items-center space-x-3">
          <span className="font-bold text-lg text-white tracking-tight">
            AI Commercial Loan Underwriting System
          </span>
        </div>
        <div className="flex items-center space-x-3">
          <span className="text-xs font-semibold px-3 py-1 bg-indigo-950/80 text-indigo-400 border border-indigo-900/60 rounded-full">
            Administrator
          </span>
        </div>
      </header>

      {/* Main Container */}
      <div className="flex-1 flex overflow-hidden">
        {/* Left Sidebar */}
        <aside className="w-64 bg-slate-900 border-r border-slate-800 flex flex-col justify-between shrink-0 p-4">
          <div className="space-y-6">
            <div className="px-3 py-2">
              <p className="text-xs font-bold text-slate-500 uppercase tracking-widest">
                Navigation
              </p>
            </div>
            <nav className="space-y-1">
              {menuItems.map((item, idx) => (
                <NavLink
                  key={idx}
                  to={item.path}
                  end={item.path === '/admin/dashboard'}
                  className={({ isActive }) =>
                    `w-full flex items-center px-4 py-2.5 rounded-lg text-sm font-semibold transition-colors duration-150 ${
                      isActive
                        ? 'bg-indigo-600 text-white shadow-md'
                        : 'text-slate-400 hover:bg-slate-800 hover:text-white'
                    }`
                  }
                >
                  {item.name}
                </NavLink>
              ))}
            </nav>
          </div>

          {/* Logout Button */}
          <div className="border-t border-slate-800 pt-4">
            <button
              type="button"
              onClick={() => navigate('/select-role')}
              className="w-full flex items-center px-4 py-2.5 rounded-lg text-sm font-semibold text-slate-400 hover:bg-red-950/20 hover:text-red-400 border border-transparent hover:border-red-900/30 transition-all cursor-pointer"
            >
              Logout
            </button>
          </div>
        </aside>

        {/* Content Area */}
        <main className="flex-1 overflow-y-auto bg-slate-950">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
