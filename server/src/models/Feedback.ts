import mongoose, { Document, Schema } from 'mongoose';

export interface IFeedback extends Document {
  hospitalId: mongoose.Types.ObjectId;
  userId: mongoose.Types.ObjectId;
  cleanliness: number;
  staffBehavior: number;
  availability: number;
  equipment: number;
  amenities: number;
  affordability: number;
  comment: string;
  aiRating: number;
  createdAt: Date;
  updatedAt: Date;
}

const feedbackSchema = new Schema<IFeedback>(
  {
    hospitalId: {
      type: Schema.Types.ObjectId,
      ref: 'Hospital',
      required: true,
    },
    userId: {
      type: Schema.Types.ObjectId,
      ref: 'User',
      required: true,
    },
    cleanliness: {
      type: Number,
      required: true,
      min: 1,
      max: 5,
    },
    staffBehavior: {
      type: Number,
      required: true,
      min: 1,
      max: 5,
    },
    availability: {
      type: Number,
      required: true,
      min: 1,
      max: 5,
    },
    equipment: {
      type: Number,
      required: true,
      min: 1,
      max: 5,
    },
    amenities: {
      type: Number,
      required: true,
      min: 1,
      max: 5,
    },
    affordability: {
      type: Number,
      required: true,
      min: 1,
      max: 5,
    },
    comment: {
      type: String,
      trim: true,
      default: '',
    },
    aiRating: {
      type: Number,
      required: true,
      min: 0,
      max: 5,
    },
  },
  {
    timestamps: true,
  }
);

export default mongoose.model<IFeedback>('Feedback', feedbackSchema);

