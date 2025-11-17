import { useState, useEffect } from 'react';
import axiosInstance from '../api/axiosInstance';
import HospitalCard from '../components/HospitalCard';

interface Hospital {
  _id: string;
  name: string;
  location: string;
  specialization: string;
  imageUrl: string;
  averageRating: number;
}

const Home = () => {
  const [hospitals, setHospitals] = useState<Hospital[]>([]);
  const [searchTerm, setSearchTerm] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchHospitals();
  }, [searchTerm]);

  const fetchHospitals = async () => {
    try {
      setLoading(true);
      const params = searchTerm ? { search: searchTerm } : {};
      const response = await axiosInstance.get('/api/hospitals', { params });
      setHospitals(response.data);
    } catch (error) {
      console.error('Error fetching hospitals:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#F3F4F6] py-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-800 mb-4">
            Find the Best Hospitals Near You
          </h1>
          <p className="text-gray-600 text-lg">
            Discover top-rated hospitals and share your experience
          </p>
        </div>

        <div className="mb-8">
          <div className="max-w-2xl mx-auto">
            <input
              type="text"
              placeholder="Search by name or location..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="w-full px-6 py-4 rounded-2xl border border-gray-300 focus:ring-2 focus:ring-[#2563EB] focus:border-transparent shadow-md"
            />
          </div>
        </div>

        {loading ? (
          <div className="text-center py-12">
            <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-[#2563EB]"></div>
          </div>
        ) : hospitals.length === 0 ? (
          <div className="text-center py-12">
            <p className="text-gray-600 text-lg">No hospitals found</p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {hospitals.map((hospital) => (
              <HospitalCard key={hospital._id} hospital={hospital} />
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default Home;

