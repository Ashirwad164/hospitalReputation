import { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import axiosInstance from '../api/axiosInstance';
import { Link } from 'react-router-dom';
import RatingStars from '../components/RatingStars';

interface Hospital {
  _id: string;
  name: string;
  location: string;
  averageRating: number;
  ratings: number[];
}

interface Feedback {
  _id: string;
  hospitalId: {
    _id: string;
    name: string;
    location: string;
  };
  cleanliness: number;
  staffBehavior: number;
  availability: number;
  equipment: number;
  amenities: number;
  affordability: number;
  comment: string;
  aiRating: number;
  createdAt: string;
}

const Dashboard = () => {
  const { user } = useAuth();
  const [hospitals, setHospitals] = useState<Hospital[]>([]);
  const [feedbacks, setFeedbacks] = useState<Feedback[]>([]);
  const [loading, setLoading] = useState(true);
  const [stats, setStats] = useState({
    totalHospitals: 0,
    totalFeedbacks: 0,
    averageRating: 0,
  });

  useEffect(() => {
    if (user?.role === 'admin') {
      fetchHospitals();
    } else {
      fetchUserFeedbacks();
    }
  }, [user]);

  const fetchHospitals = async () => {
    try {
      const response = await axiosInstance.get('/api/hospitals');
      const hospitalsData = response.data;
      setHospitals(hospitalsData);
      
      const totalFeedbacks = hospitalsData.reduce(
        (sum: number, h: Hospital) => sum + h.ratings.length,
        0
      );
      const avgRating =
        hospitalsData.length > 0
          ? hospitalsData.reduce((sum: number, h: Hospital) => sum + h.averageRating, 0) /
            hospitalsData.length
          : 0;

      setStats({
        totalHospitals: hospitalsData.length,
        totalFeedbacks,
        averageRating: avgRating,
      });
    } catch (error) {
      console.error('Error fetching hospitals:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchUserFeedbacks = async () => {
    try {
      const response = await axiosInstance.get('/api/feedback/user');
      setFeedbacks(response.data);
      setStats({
        totalHospitals: 0,
        totalFeedbacks: response.data.length,
        averageRating: 0,
      });
    } catch (error) {
      console.error('Error fetching feedbacks:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-[#F3F4F6] flex items-center justify-center">
        <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-[#2563EB]"></div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-[#F3F4F6] py-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 className="text-3xl font-bold text-gray-800 mb-8">Dashboard</h1>

        {user?.role === 'admin' ? (
          <>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
              <div className="bg-white rounded-2xl shadow-md p-6">
                <h3 className="text-gray-600 mb-2">Total Hospitals</h3>
                <p className="text-3xl font-bold text-[#2563EB]">{stats.totalHospitals}</p>
              </div>
              <div className="bg-white rounded-2xl shadow-md p-6">
                <h3 className="text-gray-600 mb-2">Total Feedbacks</h3>
                <p className="text-3xl font-bold text-[#14B8A6]">{stats.totalFeedbacks}</p>
              </div>
              <div className="bg-white rounded-2xl shadow-md p-6">
                <h3 className="text-gray-600 mb-2">Average Rating</h3>
                <p className="text-3xl font-bold text-[#2563EB]">
                  {stats.averageRating.toFixed(1)}
                </p>
              </div>
            </div>

            <div className="bg-white rounded-2xl shadow-md p-8">
              <h2 className="text-2xl font-bold text-gray-800 mb-6">All Hospitals</h2>
              {hospitals.length === 0 ? (
                <p className="text-gray-600">No hospitals yet. Add your first hospital!</p>
              ) : (
                <div className="space-y-4">
                  {hospitals.map((hospital) => (
                    <div
                      key={hospital._id}
                      className="border-b pb-4 last:border-b-0 flex justify-between items-center"
                    >
                      <div>
                        <Link
                          to={`/hospital/${hospital._id}`}
                          className="text-xl font-semibold text-gray-800 hover:text-[#2563EB] transition-all"
                        >
                          {hospital.name}
                        </Link>
                        <p className="text-gray-600">{hospital.location}</p>
                        <p className="text-sm text-gray-500">
                          {hospital.ratings.length} feedback(s)
                        </p>
                      </div>
                      <div className="flex items-center">
                        <RatingStars rating={hospital.averageRating} />
                        <span className="ml-2 text-gray-700 font-semibold">
                          {hospital.averageRating.toFixed(1)}
                        </span>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </>
        ) : (
          <div className="bg-white rounded-2xl shadow-md p-8">
            <h2 className="text-2xl font-bold text-gray-800 mb-6">My Feedbacks</h2>
            {feedbacks.length === 0 ? (
              <p className="text-gray-600">You haven't submitted any feedback yet.</p>
            ) : (
              <div className="space-y-6">
                {feedbacks.map((feedback) => (
                  <div key={feedback._id} className="border-b pb-6 last:border-b-0">
                    <div className="flex justify-between items-start mb-4">
                      <div>
                        <Link
                          to={`/hospital/${feedback.hospitalId._id}`}
                          className="text-xl font-semibold text-gray-800 hover:text-[#2563EB] transition-all"
                        >
                          {feedback.hospitalId.name}
                        </Link>
                        <p className="text-gray-600">{feedback.hospitalId.location}</p>
                        <p className="text-sm text-gray-500">
                          {new Date(feedback.createdAt).toLocaleDateString()}
                        </p>
                      </div>
                      <div className="flex items-center">
                        <RatingStars rating={feedback.aiRating} />
                        <span className="ml-2 text-gray-700 font-semibold">
                          {feedback.aiRating.toFixed(1)}
                        </span>
                      </div>
                    </div>
                    {feedback.comment && (
                      <p className="text-gray-600 mb-3">{feedback.comment}</p>
                    )}
                    <div className="grid grid-cols-2 md:grid-cols-3 gap-2 text-sm text-gray-600">
                      <div>Cleanliness: {feedback.cleanliness}/5</div>
                      <div>Staff: {feedback.staffBehavior}/5</div>
                      <div>Availability: {feedback.availability}/5</div>
                      <div>Equipment: {feedback.equipment}/5</div>
                      <div>Amenities: {feedback.amenities}/5</div>
                      <div>Affordability: {feedback.affordability}/5</div>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
};

export default Dashboard;

