import { Response } from 'express';
import Feedback from '../models/Feedback';
import Hospital from '../models/Hospital';
import { AuthRequest } from '../middlewares/authMiddleware';
import { predictRating } from '../utils/mlApiClient';

export const submitFeedback = async (req: AuthRequest, res: Response): Promise<void> => {
  try {
    const {
      hospitalId,
      cleanliness,
      staffBehavior,
      availability,
      equipment,
      amenities,
      affordability,
      comment,
    } = req.body;

    if (
      !hospitalId ||
      !cleanliness ||
      !staffBehavior ||
      !availability ||
      !equipment ||
      !amenities ||
      !affordability
    ) {
      res.status(400).json({ message: 'Please provide all required fields' });
      return;
    }

    const hospital = await Hospital.findById(hospitalId);
    if (!hospital) {
      res.status(404).json({ message: 'Hospital not found' });
      return;
    }

    // Check if user already submitted feedback for this hospital
    const existingFeedback = await Feedback.findOne({
      hospitalId,
      userId: req.userId,
    });

    if (existingFeedback) {
      res.status(400).json({ message: 'You have already submitted feedback for this hospital' });
      return;
    }

    // Call ML API to predict rating
    const aiRating = await predictRating({
      cleanliness,
      staffBehavior,
      availability,
      equipment,
      amenities,
      affordability,
    });

    // Create feedback
    const feedback = await Feedback.create({
      hospitalId,
      userId: req.userId!,
      cleanliness,
      staffBehavior,
      availability,
      equipment,
      amenities,
      affordability,
      comment: comment || '',
      aiRating,
    });

    // Update hospital ratings
    hospital.ratings.push(aiRating);
    const sum = hospital.ratings.reduce((acc, rating) => acc + rating, 0);
    hospital.averageRating = sum / hospital.ratings.length;
    await hospital.save();

    res.status(201).json(feedback);
  } catch (error) {
    console.error('Submit feedback error:', error);
    res.status(500).json({ message: 'Server error' });
  }
};

export const getFeedbacksByHospital = async (
  req: AuthRequest,
  res: Response
): Promise<void> => {
  try {
    const { hospitalId } = req.params;
    const feedbacks = await Feedback.find({ hospitalId })
      .populate('userId', 'name email')
      .sort({ createdAt: -1 });

    res.status(200).json(feedbacks);
  } catch (error) {
    console.error('Get feedbacks error:', error);
    res.status(500).json({ message: 'Server error' });
  }
};

export const getUserFeedbacks = async (req: AuthRequest, res: Response): Promise<void> => {
  try {
    const feedbacks = await Feedback.find({ userId: req.userId })
      .populate('hospitalId', 'name location')
      .sort({ createdAt: -1 });

    res.status(200).json(feedbacks);
  } catch (error) {
    console.error('Get user feedbacks error:', error);
    res.status(500).json({ message: 'Server error' });
  }
};

