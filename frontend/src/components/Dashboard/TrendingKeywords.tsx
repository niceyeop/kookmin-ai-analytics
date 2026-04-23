import React, { useEffect, useState, useMemo } from 'react';

const colors = ['#3B82F6','#EF4444','#10B981','#F59E0B','#8B5CF6','#EC4899','#06B6D4','#F97316'];

const TrendingKeywords: React.FC = () => {
  const [keywords, setKeywords] = useState<any[]>([]);

  useEffect(() => {
    fetch('/api/v1/realtime/trending-keywords?days=3')
      .then(r=>r.json()).then(j=>{if(j.success) setKeywords(j.data);}).catch(console.error);
  }, []);

  const items = useMemo(() => {
    if(!keywords.length) return [];
    const max = Math.max(...keywords.map((k: any)=>k.total_pv));
    const min = Math.min(...keywords.map((k: any)=>k.total_pv));
    return keywords.slice(0,50).map((kw: any,i: number)=>{
      const n = max===min?0.5:(kw.total_pv-min)/(max-min);
      return {...kw, fontSize:12+n*36, color:colors[i%colors.length], opacity:0.6+n*0.4};
    });
  }, [keywords]);

  return (
    <div style={{background:'#fff',borderRadius:12,padding:20,marginBottom:16}}>
      <h3>트렌딩 키워드</h3>
      <div style={{display:'flex',flexWrap:'wrap',gap:4,justifyContent:'center',minHeight:150}}>
        {items.map((i: any)=>(
          <span key={i.keyword} style={{fontSize:i.fontSize,color:i.color,opacity:i.opacity,
            padding:'4px 8px',cursor:'pointer'}} title={`PV: ${i.total_pv}`}>{i.keyword}</span>
        ))}
      </div>
    </div>
  );
};
export default TrendingKeywords;
