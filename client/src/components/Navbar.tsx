import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

const Navbar = () => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = async () => {
    await logout();
    navigate('/');
  };

  return (
    <nav className="bg-white shadow-md rounded-2xl mx-4 mt-4 mb-6">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          <Link to="/" className="flex items-center space-x-2">
            <span className="text-2xl font-bold text-[#2563EB]">🏥 Hospital Insight</span>
          </Link>

          <div className="flex items-center space-x-4">
            {user ? (
              <>
                {user.role === 'admin' && (
                  <Link
                    to="/add-hospital"
                    className="text-[#2563EB] hover:text-[#14B8A6] transition-all px-4 py-2 rounded-lg hover:bg-[#F3F4F6]"
                  >
                    Add Hospital
                  </Link>
                )}
                <Link
                  to="/dashboard"
                  className="text-[#2563EB] hover:text-[#14B8A6] transition-all px-4 py-2 rounded-lg hover:bg-[#F3F4F6]"
                >
                  Dashboard
                </Link>
                <span className="text-gray-700">Welcome, {user.name}</span>
                <button
                  onClick={handleLogout}
                  className="bg-[#2563EB] text-white px-4 py-2 rounded-lg hover:bg-[#1d4ed8] transition-all"
                >
                  Logout
                </button>
              </>
            ) : (
              <>
                <Link
                  to="/login"
                  className="text-[#2563EB] hover:text-[#14B8A6] transition-all px-4 py-2 rounded-lg hover:bg-[#F3F4F6]"
                >
                  Login
                </Link>
                <Link
                  to="/signup"
                  className="bg-[#2563EB] text-white px-4 py-2 rounded-lg hover:bg-[#1d4ed8] transition-all"
                >
                  Sign Up
                </Link>
              </>
            )}
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;

