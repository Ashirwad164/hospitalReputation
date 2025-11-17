import { Response } from 'express';
import Hospital from '../models/Hospital';
import { AuthRequest } from '../middlewares/authMiddleware';

export const getAllHospitals = async (req: AuthRequest, res: Response): Promise<void> => {
  try {
    const { search } = req.query;
    let query: any = {};

    if (search) {
      query = {
        $or: [
          { name: { $regex: search, $options: 'i' } },
          { location: { $regex: search, $options: 'i' } },
        ],
      };
    }

    const hospitals = await Hospital.find(query)
      .populate('createdBy', 'name email')
      .sort({ averageRating: -1 });

    res.status(200).json(hospitals);
  } catch (error) {
    console.error('Get hospitals error:', error);
    res.status(500).json({ message: 'Server error' });
  }
};

export const getHospitalById = async (req: AuthRequest, res: Response): Promise<void> => {
  try {
    const { id } = req.params;
    const hospital = await Hospital.findById(id).populate('createdBy', 'name email');

    if (!hospital) {
      res.status(404).json({ message: 'Hospital not found' });
      return;
    }

    res.status(200).json(hospital);
  } catch (error) {
    console.error('Get hospital error:', error);
    res.status(500).json({ message: 'Server error' });
  }
};

export const createHospital = async (req: AuthRequest, res: Response): Promise<void> => {
  try {
    const { name, location, specialization, contact, description, imageUrl } = req.body;

    if (!name || !location || !specialization || !contact || !description) {
      res.status(400).json({ message: 'Please provide all required fields' });
      return;
    }

    const hospital = await Hospital.create({
      name,
      location,
      specialization,
      contact,
      description,
      imageUrl: imageUrl || 'https://via.placeholder.com/400x300?text=Hospital',
      createdBy: req.userId,
    });

    res.status(201).json(hospital);
  } catch (error) {
    console.error('Create hospital error:', error);
    res.status(500).json({ message: 'Server error' });
  }
};

