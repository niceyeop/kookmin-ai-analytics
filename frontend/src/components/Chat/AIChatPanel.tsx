import React, { useState, useRef, useEffect, useCallback } from 'react';

interface ChatMessage { id: string; role: 'user'|'assistant'; content: string; timestamp: string; }

const TEMPLATES = [
  { label: '내 기사 성과', prompt: '내 기사 중 지난주 가장 많이 읽힌 기사는?', icon: '📊' },
  { label: '메인 추천', prompt: '홈페이지 메인에 띄워야 할 기사 추천해줘', icon: '🏠' },
  { label: '섹션 트렌드', prompt: '이번 주 섹션별 트렌드를 분석해줘', icon: '📈' },
  { label: '독자 여정', prompt: '최근 30일간 독자 여정을 분석해줘', icon: '🧭' },
  { label: '발행 시간', prompt: '기사 발행 최적 시간대는?', icon: '⏰' },
  { label: '기자 랭킹', prompt: '이번 주 기자별 PV 랭킹', icon: '🏆' },
];

const AIChatPanel: React.FC = () => {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const endRef = useRef<HTMLDivElement>(null);

  useEffect(() => { endRef.current?.scrollIntoView({ behavior: 'smooth' }); }, [messages]);

  const send = useCallback(async (text?: string) => {
    const msg = text || input.trim();
    if (!msg || loading) return;
    setMessages(p => [...p, {id:`u-${Date.now()}`, role:'user', content:msg, timestamp:new Date().toISOString()}]);
    setInput(''); setLoading(true);
    try {
      const res = await fetch('/api/v1/chat/', {
        method:'POST', headers:{'Content-Type':'application/json'},
        body: JSON.stringify({message:msg, user_id:'user', user_name:'기자', user_department:'편집국'})
      });
      const data = await res.json();
      setMessages(p => [...p, {id:`a-${Date.now()}`, role:'assistant', content:data.answer, timestamp:data.timestamp}]);
    } catch {
      setMessages(p => [...p, {id:`e-${Date.now()}`, role:'assistant', content:'오류가 발생했습니다.', timestamp:new Date().toISOString()}]);
    } finally { setLoading(false); }
  }, [input, loading]);

  return (
    <div style={{background:'#fff',borderRadius:12,height:'calc(100vh - 48px)',display:'flex',flexDirection:'column'}}>
      <div style={{padding:'20px 24px',borderBottom:'1px solid #e2e8f0'}}>
        <h2 style={{margin:0}}>AI 데이터 분석</h2>
      </div>
      {messages.length === 0 && (
        <div style={{padding:24}}>
          <p style={{color:'#64748b'}}>무엇을 분석할까요?</p>
          <div style={{display:'grid',gridTemplateColumns:'repeat(3,1fr)',gap:12}}>
            {TEMPLATES.map(t => (
              <button key={t.label} onClick={() => send(t.prompt)}
                style={{padding:16,border:'1px solid #e2e8f0',borderRadius:8,background:'#f8fafc',cursor:'pointer',textAlign:'left'}}>
                <span style={{fontSize:24}}>{t.icon}</span><br/><span style={{fontSize:14}}>{t.label}</span>
              </button>
            ))}
          </div>
        </div>
      )}
      <div style={{flex:1,overflowY:'auto',padding:24}}>
        {messages.map(m => (
          <div key={m.id} style={{display:'flex',gap:12,marginBottom:16,justifyContent:m.role==='user'?'flex-end':'flex-start'}}>
            {m.role==='assistant' && <span style={{fontSize:24}}>🤖</span>}
            <div style={{maxWidth:'70%',padding:'12px 16px',borderRadius:12,
              background:m.role==='user'?'#3b82f6':'#f1f5f9',color:m.role==='user'?'#fff':'#1e293b',whiteSpace:'pre-wrap'}}>
              {m.content}
            </div>
          </div>
        ))}
        {loading && <div style={{color:'#64748b'}}>🤖 분석 중...</div>}
        <div ref={endRef}/>
      </div>
      <div style={{padding:16,borderTop:'1px solid #e2e8f0',display:'flex',gap:8}}>
        <input value={input} onChange={e=>setInput(e.target.value)}
          onKeyDown={e=>{if(e.key==='Enter'){e.preventDefault();send();}}}
          placeholder="자연어로 입력하세요..." style={{flex:1,padding:'12px 16px',border:'1px solid #e2e8f0',borderRadius:8}}/>
        <button onClick={()=>send()} disabled={!input.trim()||loading}
          style={{padding:'12px 24px',background:'#3b82f6',color:'#fff',border:'none',borderRadius:8,cursor:'pointer'}}>전송</button>
      </div>
    </div>
  );
};

export default AIChatPanel;
