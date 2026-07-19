import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Home from './pages/Home';
import SelectRole from './pages/SelectRole';
import BankLogin from './pages/BankLogin';
import CustomerLogin from './pages/CustomerLogin';
import AdminLogin from './pages/AdminLogin';
import CompanyRegistration from './pages/CompanyRegistration';
import BankDashboard from './pages/BankDashboard';
import BankApplicationDetails from './pages/BankApplicationDetails';
import BankDocumentReview from './pages/BankDocumentReview';
import BankApplicationSummary from './pages/BankApplicationSummary';
import BankApplicationFeedback from './pages/BankApplicationFeedback';
import BankApplicationDecision from './pages/BankApplicationDecision';
import CustomerDashboard from './pages/CustomerDashboard';
import AdminDashboard from './pages/AdminDashboard';
import AdminPolicies from './pages/AdminPolicies';
import AdminDatasets from './pages/AdminDatasets';
import AdminUsers from './pages/AdminUsers';
import AdminSystem from './pages/AdminSystem';

import CustomerLayout from './layouts/CustomerLayout';
import BankOfficerLayout from './layouts/BankOfficerLayout';
import AdminLayout from './layouts/AdminLayout';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Public Routes */}
        <Route path="/" element={<Home />} />
        <Route path="/select-role" element={<SelectRole />} />
        <Route path="/login/bank" element={<BankLogin />} />
        <Route path="/login/customer" element={<CustomerLogin />} />
        <Route path="/login/admin" element={<AdminLogin />} />
        <Route path="/register/customer" element={<CompanyRegistration />} />

        {/* Customer Routes (under CustomerLayout) */}
        <Route element={<CustomerLayout />}>
          <Route path="/customer/dashboard" element={<CustomerDashboard defaultTab="upload" />} />
          <Route path="/customer/upload-documents" element={<CustomerDashboard defaultTab="upload" />} />
          <Route path="/customer/application-status" element={<CustomerDashboard defaultTab="status" />} />
          <Route path="/customer/feedback-notifications" element={<CustomerDashboard defaultTab="feedback" />} />
        </Route>

        {/* Bank Officer Routes (under BankOfficerLayout) */}
        <Route element={<BankOfficerLayout />}>
          <Route path="/bank/dashboard" element={<BankDashboard />} />
          <Route path="/bank/application/:id" element={<BankApplicationDetails />} />
          <Route path="/bank/application/:id/review" element={<BankDocumentReview />} />
          <Route path="/bank/application/:id/documents" element={<BankDocumentReview />} />
          <Route path="/bank/application/:id/summary" element={<BankApplicationSummary />} />
          <Route path="/bank/application/:id/feedback" element={<BankApplicationFeedback />} />
          <Route path="/bank/application/:id/final-decision" element={<BankApplicationDecision />} />
        </Route>

        {/* Administrator Routes (under AdminLayout) */}
        <Route element={<AdminLayout />}>
          <Route path="/admin/dashboard" element={<AdminDashboard />} />
          <Route path="/admin/policies" element={<AdminPolicies />} />
          <Route path="/admin/datasets" element={<AdminDatasets />} />
          <Route path="/admin/users" element={<AdminUsers />} />
          <Route path="/admin/system" element={<AdminSystem />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;
