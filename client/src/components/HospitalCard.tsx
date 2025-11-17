import { Link } from 'react-router-dom';
import RatingStars from './RatingStars';

interface HospitalCardProps {
  hospital: {
    _id: string;
    name: string;
    location: string;
    specialization: string;
    imageUrl: string;
    averageRating: number;
  };
}

const HospitalCard = ({ hospital }: HospitalCardProps) => {
  return (
    <Link to={`/hospital/${hospital._id}`}>
      <div className="bg-white rounded-2xl shadow-md hover:shadow-xl transition-all overflow-hidden cursor-pointer">
        <img
          src={hospital.imageUrl}
          alt={hospital.name}
          className="w-full h-48 object-cover"
        />
        <div className="p-6">
          <h3 className="text-xl font-bold text-gray-800 mb-2">{hospital.name}</h3>
          <p className="text-gray-600 mb-2">
            <span className="text-[#14B8A6]">📍</span> {hospital.location}
          </p>
          <p className="text-gray-600 mb-4">
            <span className="text-[#2563EB]">🏥</span> {hospital.specialization}
          </p>
          <div className="flex items-center justify-between">
            <RatingStars rating={hospital.averageRating} />
            <span className="text-gray-700 font-semibold">
              {hospital.averageRating.toFixed(1)} / 5.0
            </span>
          </div>
        </div>
      </div>
    </Link>
  );
};

export default HospitalCard;

