import React from 'react';
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom';
import { ChangePasswordScreen } from './pages/ChangePasswordScreen.tsx';
import { ProfileScreen } from './pages/ProfileScreen.tsx';
import { EditProfileScreen } from './pages/EditProfileScreen.tsx';
import { SignInScreen } from './pages/SignInScreen.tsx';
import { ClassScheduleScreen } from './pages/ClassScheduleScreen.tsx';
import { CreateClassScreen } from './pages/CreateClassScreen.tsx';
import { ClassDetailsScreen } from './pages/ClassDetailsScreen.tsx';
import { EditClassScreen } from './pages/EditClassScreen.tsx';
import { NotificationsScreen } from './pages/NotificationsScreen.tsx';
import { ClassBookingScreen } from './pages/ClassBookingScreen.tsx';
import { MyBookingsScreen } from './pages/MyBookingsScreen.tsx';
import { ClassAttendeeListScreen } from './pages/ClassAttendeeListScreen.tsx';

const App: React.FC = () => {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-gray-100">
        <nav className="bg-white shadow p-4 mb-8">
          <div className="max-w-7xl mx-auto flex gap-4">
            <Link to="/" className="text-blue-600 hover:underline">Home</Link>
            <Link to="/sign-in" className="text-blue-600 hover:underline">Sign In</Link>
            <Link to="/profile" className="text-blue-600 hover:underline">Profile</Link>
            <Link to="/change-password" className="text-blue-600 hover:underline">Change Password</Link>
            <Link to="/classes" className="text-blue-600 hover:underline">Classes</Link>
            <Link to="/my-bookings" className="text-blue-600 hover:underline">My Bookings</Link>
            <Link to="/notifications" className="text-blue-600 hover:underline">Notifications</Link>
          </div>
        </nav>
        <main className="max-w-7xl mx-auto px-4">
          <Routes>
            <Route path="/" element={<div>Welcome to Gym Class Booking</div>} />
            <Route path="/sign-in" element={<SignInScreen />} />
            <Route path="/profile" element={<ProfileScreen />} />
            <Route path="/profile/edit" element={<EditProfileScreen />} />
            <Route path="/change-password" element={<ChangePasswordScreen />} />
            <Route path="/classes" element={<ClassScheduleScreen />} />
            <Route path="/classes/create" element={<CreateClassScreen />} />
            <Route path="/classes/:id" element={<ClassDetailsScreen />} />
            <Route path="/classes/:id/edit" element={<EditClassScreen />} />
            <Route path="/classes/:id/book" element={<ClassBookingScreen />} />
            <Route path="/classes/:id/attendees" element={<ClassAttendeeListScreen />} />
            <Route path="/my-bookings" element={<MyBookingsScreen />} />
            <Route path="/notifications" element={<NotificationsScreen />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
};

export default App;