interface RatingStarsProps {
  rating: number;
  size?: 'sm' | 'md' | 'lg';
}

const RatingStars = ({ rating, size = 'md' }: RatingStarsProps) => {
  const fullStars = Math.floor(rating);
  const hasHalfStar = rating % 1 >= 0.5;
  const emptyStars = 5 - fullStars - (hasHalfStar ? 1 : 0);

  const sizeClasses = {
    sm: 'w-4 h-4',
    md: 'w-5 h-5',
    lg: 'w-6 h-6',
  };

  return (
    <div className="flex items-center space-x-1">
      {[...Array(fullStars)].map((_, i) => (
        <span key={i} className={`${sizeClasses[size]} text-yellow-400`}>
          ★
        </span>
      ))}
      {hasHalfStar && (
        <span className={`${sizeClasses[size]} text-yellow-400`}>☆</span>
      )}
      {[...Array(emptyStars)].map((_, i) => (
        <span key={i} className={`${sizeClasses[size]} text-gray-300`}>
          ★
        </span>
      ))}
    </div>
  );
};

export default RatingStars;

