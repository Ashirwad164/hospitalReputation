import { Router } from 'express';
import {
  submitFeedback,
  getFeedbacksByHospital,
  getUserFeedbacks,
} from '../controllers/feedbackController';
import { authMiddleware } from '../middlewares/authMiddleware';

const router = Router();

router.post('/', authMiddleware, submitFeedback);
router.get('/hospital/:hospitalId', getFeedbacksByHospital);
router.get('/user', authMiddleware, getUserFeedbacks);

export default router;

