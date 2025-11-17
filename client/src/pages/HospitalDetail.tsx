import { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import axiosInstance from '../api/axiosInstance';
import { useAuth } from '../context/AuthContext';
import RatingStars from '../components/RatingStars';
import FeedbackForm from '../components/FeedbackForm';

interface Hospital {
  _id: string;
  name: string;
  location: string;
  specialization: string;
  contact: string;
  description: string;
  imageUrl: string;
  averageRating: number;
}

interface Feedback {
  _id: string;
  userId: {
    name: string;
    email: string;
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

const HospitalDetail = () => {
  const { id } = useParams<{ id: string }>();
  const { user } = useAuth();
  const [hospital, setHospital] = useState<Hospital | null>(null);
  const [feedbacks, setFeedbacks] = useState<Feedback[]>([]);
  const [loading, setLoading] = useState(true);
  const [showFeedbackForm, setShowFeedbackForm] = useState(false);

  useEffect(() => {
    fetchHospital();
    fetchFeedbacks();
  }, [id]);

  const fetchHospital = async () => {
    try {
      const response = await axiosInstance.get(`/api/hospitals/${id}`);
      setHospital(response.data);
    } catch (error) {
      console.error('Error fetching hospital:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchFeedbacks = async () => {
    try {
      const response = await axiosInstance.get(`/api/feedback/hospital/${id}`);
      setFeedbacks(response.data);
    } catch (error) {
      console.error('Error fetching feedbacks:', error);
    }
  };

  const handleFeedbackSuccess = () => {
    setShowFeedbackForm(false);
    fetchHospital();
    fetchFeedbacks();
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-[#F3F4F6] flex items-center justify-center">
        <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-[#2563EB]"></div>
      </div>
    );
  }

  if (!hospital) {
    return (
      <div className="min-h-screen bg-[#F3F4F6] flex items-center justify-center">
        <p className="text-gray-600 text-lg">Hospital not found</p>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-[#F3F4F6] py-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="bg-white rounded-2xl shadow-md overflow-hidden mb-6">
          <img
            src={hospital.imageUrl}
            alt={hospital.name}
            className="w-full h-64 object-cover"
          />
          <div className="p-8">
            <h1 className="text-3xl font-bold text-gray-800 mb-4">{hospital.name}</h1>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
              <div className="flex items-center text-gray-600">
                <span className="text-[#14B8A6] mr-2">📍</span>
                {hospital.location}
              </div>
              <div className="flex items-center text-gray-600">
                <span className="text-[#2563EB] mr-2">🏥</span>
                {hospital.specialization}
              </div>
              <div className="flex items-center text-gray-600">
                <span className="text-[#14B8A6] mr-2">📞</span>
                {hospital.contact}
              </div>
              <div className="flex items-center">
                <RatingStars rating={hospital.averageRating} size="lg" />
                <span className="ml-2 text-gray-700 font-semibold text-lg">
                  {hospital.averageRating.toFixed(1)} / 5.0
                </span>
              </div>
            </div>
            <div className="border-t pt-6">
              <h3 className="text-xl font-semibold text-gray-800 mb-2">Description</h3>
              <p className="text-gray-600">{hospital.description}</p>
            </div>
          </div>
        </div>

        {user && !showFeedbackForm && (
          <div className="mb-6">
            <button
              onClick={() => setShowFeedbackForm(true)}
              className="bg-[#2563EB] text-white px-6 py-3 rounded-lg hover:bg-[#1d4ed8] transition-all font-semibold"
            >
              Give Feedback
            </button>
          </div>
        )}

        {user && showFeedbackForm && (
          <div className="mb-6">
            <FeedbackForm hospitalId={hospital._id} onSuccess={handleFeedbackSuccess} />
          </div>
        )}

        <div className="bg-white rounded-2xl shadow-md p-8">
          <h2 className="text-2xl font-bold text-gray-800 mb-6">User Feedback</h2>
          {feedbacks.length === 0 ? (
            <p className="text-gray-600">No feedback yet. Be the first to review!</p>
          ) : (
            <div className="space-y-6">
              {feedbacks.map((feedback) => (
                <div key={feedback._id} className="border-b pb-6 last:border-b-0">
                  <div className="flex justify-between items-start mb-4">
                    <div>
                      <p className="font-semibold text-gray-800">{feedback.userId.name}</p>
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
      </div>
    </div>
  );
};

export default HospitalDetail;

