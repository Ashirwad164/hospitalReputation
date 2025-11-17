import mongoose, { Document, Schema } from 'mongoose';

export interface IHospital extends Document {
  name: string;
  location: string;
  specialization: string;
  contact: string;
  description: string;
  imageUrl: string;
  ratings: number[];
  averageRating: number;
  createdBy: mongoose.Types.ObjectId;
  createdAt: Date;
  updatedAt: Date;
}

const hospitalSchema = new Schema<IHospital>(
  {
    name: {
      type: String,
      required: true,
      trim: true,
    },
    location: {
      type: String,
      required: true,
      trim: true,
    },
    specialization: {
      type: String,
      required: true,
      trim: true,
    },
    contact: {
      type: String,
      required: true,
      trim: true,
    },
    description: {
      type: String,
      required: true,
      trim: true,
    },
    imageUrl: {
      type: String,
      default: 'https://via.placeholder.com/400x300?text=Hospital',
    },
    ratings: {
      type: [Number],
      default: [],
    },
    averageRating: {
      type: Number,
      default: 0,
      min: 0,
      max: 5,
    },
    createdBy: {
      type: Schema.Types.ObjectId,
      ref: 'User',
      required: true,
    },
  },
  {
    timestamps: true,
  }
);

export default mongoose.model<IHospital>('Hospital', hospitalSchema);

