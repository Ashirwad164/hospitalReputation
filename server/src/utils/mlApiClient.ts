import axios from 'axios';

export interface MLInput {
  cleanliness: number;
  staffBehavior: number;
  availability: number;
  equipment: number;
  amenities: number;
  affordability: number;
}

export interface MLOutput {
  predicted_rating: number;
}

const ML_API_URL = process.env.ML_API_URL || 'http://localhost:5001/predict';

export const predictRating = async (input: MLInput): Promise<number> => {
  try {
    const response = await axios.post<MLOutput>(ML_API_URL, input);
    return response.data.predicted_rating;
  } catch (error) {
    console.error('ML API Error:', error);
    // Fallback to weighted average if ML API fails
    const fallbackRating =
      0.25 * input.cleanliness +
      0.2 * input.staffBehavior +
      0.15 * input.availability +
      0.15 * input.equipment +
      0.15 * input.amenities +
      0.1 * input.affordability;
    return Math.round(fallbackRating * 10) / 10;
  }
};

