import './App.css';
import ProfileTabs from './components/ProfileTabs.jsx';
import Gallery from './components/Gallery.jsx';

export default function App() {
  return (
    <div className="screen">
      <div className="left-blank" />
      <main className="right-widgets">
        <ProfileTabs />
        <Gallery />
      </main>
    </div>
  );
}
