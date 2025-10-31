# Vaquita Awareness Website - API Contracts

## Overview
This document outlines the API contracts and integration plan for the Vaquita awareness website backend integration.

## Current Mock Data in Frontend
Located in `/app/frontend/src/mock.js`:
- Vaquita facts and basic information
- Threats data with severity levels
- Conservation actions and organizations
- Petition information with signature counts
- Educational resources
- Timeline data

## API Endpoints to Implement

### 1. Core Data Endpoints

#### GET `/api/vaquita-facts`
**Purpose**: Get basic vaquita information
**Response**: 
```json
{
  "basicInfo": {
    "scientificName": "Phocoena sinus",
    "currentPopulation": "< 10",
    "habitat": "Northern Gulf of California, Mexico",
    "discoveryYear": 1958,
    "status": "Critically Endangered"
  }
}
```

#### GET `/api/threats`
**Purpose**: Get threat information with severity levels
**Response**: Array of threat objects with id, title, severity, description, impact

#### GET `/api/timeline`
**Purpose**: Get conservation timeline events
**Response**: Array of timeline events with year and event description

### 2. Action Endpoints

#### GET `/api/petitions`
**Purpose**: Get active petition information
**Response**: Array of petition objects with current signature counts

#### POST `/api/petitions/:id/sign`
**Purpose**: Record petition signature (mock implementation)
**Body**: `{ "email": "user@example.com", "name": "User Name" }`
**Response**: `{ "success": true, "message": "Signature recorded" }`

#### GET `/api/organizations`
**Purpose**: Get conservation organizations for donations
**Response**: Array of organization objects

### 3. Engagement Endpoints

#### POST `/api/guess-submission`
**Purpose**: Record user guesses for analytics
**Body**: `{ "guess": 50, "actual": "<10" }`
**Response**: `{ "message": "Guess recorded", "correct_answer": "<10" }`

#### POST `/api/newsletter-signup`
**Purpose**: Newsletter subscription
**Body**: `{ "email": "user@example.com" }`
**Response**: `{ "success": true, "message": "Subscription confirmed" }`

#### GET `/api/resources`
**Purpose**: Get educational resources
**Response**: Array of resource objects with download links

### 4. Contact & Feedback

#### POST `/api/contact`
**Purpose**: Contact form submissions
**Body**: `{ "email": "user@example.com", "message": "..." }`
**Response**: `{ "success": true, "message": "Message sent" }`

## Database Schema

### Collections:

#### `petition_signatures`
```javascript
{
  _id: ObjectId,
  petitionId: String,
  email: String,
  name: String,
  timestamp: Date,
  ipAddress: String
}
```

#### `newsletter_subscriptions`
```javascript
{
  _id: ObjectId,
  email: String,
  subscribed: Boolean,
  timestamp: Date
}
```

#### `user_guesses`
```javascript
{
  _id: ObjectId,
  guess: Number,
  timestamp: Date,
  ipAddress: String
}
```

#### `contact_messages`
```javascript
{
  _id: ObjectId,
  email: String,
  message: String,
  timestamp: Date,
  status: String // 'new', 'responded'
}
```

## Frontend Integration Plan

### Files to Update:
1. **HomePage.jsx** - Connect guess submission and newsletter signup
2. **Action.jsx** - Connect petition signing and donation tracking
3. **Resources.jsx** - Connect resource downloads and analytics
4. **All pages** - Remove mock data imports, add API calls

### API Integration Pattern:
```javascript
const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

// Replace mock data with:
const fetchVaquitaFacts = async () => {
  const response = await axios.get(`${API}/vaquita-facts`);
  return response.data;
};
```

## Error Handling
- Implement proper error states for all API calls
- Fallback to cached data when possible
- User-friendly error messages
- Loading states for all async operations

## Analytics & Tracking
- Track user interactions (petition signs, donations, newsletter signups)
- Monitor popular resources and downloads
- Record user engagement metrics

## Security Considerations
- Rate limiting on submission endpoints
- Email validation for subscriptions
- Input sanitization for all user data
- CORS configuration

## Third-Party Integrations

### Future Enhancements:
1. **Real Petition APIs** - Integrate with Change.org, Care2 APIs
2. **Donation Processing** - Stripe/PayPal for direct donations
3. **Email Service** - SendGrid for newsletter management
4. **Analytics** - Google Analytics for detailed tracking

## Implementation Priority
1. Core data endpoints (facts, threats, timeline)
2. User engagement (guesses, newsletter)
3. Action endpoints (petitions, contact)
4. Resources and downloads
5. Analytics and tracking