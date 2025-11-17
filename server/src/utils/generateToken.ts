import jwt from 'jsonwebtoken';

export const generateToken = (userId: string, role: string): string => {
  const jwtSecret = process.env.JWT_SECRET || 'your-secret-key-change-in-production';
  return jwt.sign({ userId, role }, jwtSecret, {
    expiresIn: '7d',
  });
};

