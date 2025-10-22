import { useState } from 'react';

const TABS = [
  { id: 'about', label: 'About Me' },
  { id: 'experiences', label: 'Experiences' },
  { id: 'recommended', label: 'Recommended' },
];

const TAB_CONTENT = {
  about:
    "Hello! I'm Dave, your sales rep here from Salesforce. I've been working at this awesome company for 3 years now.\n\nI was born and raised in Albany, NY & have been living in Santa Carla for the past 10 years with my wife Tiffany and my 4 year old twin daughters - Emma and Ella. Both of them are just starting school, so my calendar is usually blocked between 9–10 AM. This is a great time to reach me if you have any questions or need help with your Salesforce org.",
  experiences:
    'Over the last 3 years at Salesforce, I have led 25+ customer onboardings, delivered 40+ sales enablement workshops, and partnered with success managers to improve adoption across SMB accounts. I specialize in Sales Cloud, CPQ basics, and process automation with Flow.',
  recommended:
    '“Dave is thoughtful and proactive. He helped us streamline our opportunity stages and cut our sales cycle by 12%.” — Priya K.\n\n“Great communicator and a true partner. Dave went the extra mile to help us prepare for a busy Q4.” — Jordan M.',
};

export default function ProfileTabs() {
  const [activeTab, setActiveTab] = useState('about');

  return (
    <section className="widget-card">
      <div className="widget-card__chrome">
        <span className="chrome-dot" />
        <span className="chrome-dot" />
        <span className="chrome-dot" />
      </div>

      <div className="tabs">
        {TABS.map((tab) => (
          <button
            key={tab.id}
            className={
              'tab' + (activeTab === tab.id ? ' tab--active' : '')
            }
            onClick={() => setActiveTab(tab.id)}
            type="button"
          >
            {tab.label}
          </button>
        ))}
      </div>

      <div className="tab-panel">
        <p className="panel-text">{TAB_CONTENT[activeTab]}</p>
      </div>
    </section>
  );
}
