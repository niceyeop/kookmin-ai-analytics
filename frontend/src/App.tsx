import React, { useState } from 'react';
import RealtimePVChart from './components/Dashboard/RealtimePVChart';
import ReporterRanking from './components/Dashboard/ReporterRanking';
import TrendingKeywords from './components/Dashboard/TrendingKeywords';
import AIChatPanel from './components/Chat/AIChatPanel';

type TabType = 'dashboard' | 'chat' | 'templates' | 'reports';

const App: React.FC = () => {
  const [activeTab, setActiveTab] = useState<TabType>('dashboard');

  return (
    <div style={{ display: 'flex', minHeight: '100vh' }}>
      <nav style={{ width: 240, background: '#1e293b', color: '#fff', padding: 20 }}>
        <h1 style={{ fontSize: 20 }}>국민일보 AI 분석툴</h1>
        <ul style={{ listStyle: 'none', padding: 0, marginTop: 30 }}>
          {(['dashboard','chat','templates','reports'] as TabType[]).map(tab => (
            <li key={tab} onClick={() => setActiveTab(tab)}
              style={{ padding: '12px 16px', cursor: 'pointer', borderRadius: 8,
                background: activeTab === tab ? '#334155' : 'transparent', marginBottom: 4 }}>
              {tab === 'dashboard' ? '📊 대시보드' : tab === 'chat' ? '💬 AI 분석 챗' :
               tab === 'templates' ? '📋 템플릿' : '📑 리포트'}
            </li>
          ))}
        </ul>
      </nav>
      <main style={{ flex: 1, padding: 24, background: '#f1f5f9' }}>
        {activeTab === 'dashboard' && <div><RealtimePVChart /><TrendingKeywords /><ReporterRanking /></div>}
        {activeTab === 'chat' && <AIChatPanel />}
        {activeTab === 'templates' && <div style={{background:'#fff',borderRadius:12,padding:20}}><h2>프롬프트 템플릿</h2></div>}
        {activeTab === 'reports' && <div style={{background:'#fff',borderRadius:12,padding:20}}><h2>인사이트 리포트</h2></div>}
      </main>
    </div>
  );
};

export default App;
