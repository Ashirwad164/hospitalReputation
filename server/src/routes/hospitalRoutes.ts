import { Router } from 'express';
import {
  getAllHospitals,
  getHospitalById,
  createHospital,
} from '../controllers/hospitalController';
import { authMiddleware } from '../middlewares/authMiddleware';
import { adminMiddleware } from '../middlewares/authMiddleware';

const router = Router();

router.get('/', getAllHospitals);
router.get('/:id', getHospitalById);
router.post('/', authMiddleware, adminMiddleware, createHospital);

export default router;

