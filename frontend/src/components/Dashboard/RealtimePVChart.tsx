import React, { useEffect, useState } from 'react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

const RealtimePVChart: React.FC = () => {
  const [data, setData] = useState<any[]>([]);
  const [range, setRange] = useState(24);

  useEffect(() => {
    fetch(`/api/v1/realtime/pv?hours=${range}`)
      .then(r=>r.json()).then(j=>{if(j.success) setData(j.data.map((d:any)=>({
        ...d, hour_bucket: new Date(d.hour_bucket).toLocaleTimeString('ko-KR',{hour:'2-digit',minute:'2-digit'})
      })));}).catch(console.error);
  }, [range]);

  return (
    <div style={{background:'#fff',borderRadius:12,padding:20,marginBottom:16}}>
      <div style={{display:'flex',justifyContent:'space-between',marginBottom:16}}>
        <h3 style={{margin:0}}>실시간 PV 추이</h3>
        <div>{[6,12,24,48].map(h=>(
          <button key={h} onClick={()=>setRange(h)}
            style={{padding:'6px 12px',margin:'0 2px',border:'1px solid #e2e8f0',borderRadius:6,
              background:range===h?'#3b82f6':'#fff',color:range===h?'#fff':'#333',cursor:'pointer'}}>{h}h</button>
        ))}</div>
      </div>
      <ResponsiveContainer width="100%" height={300}>
        <AreaChart data={data}>
          <CartesianGrid strokeDasharray="3 3"/><XAxis dataKey="hour_bucket"/><YAxis/>
          <Tooltip/><Area type="monotone" dataKey="pageviews" stroke="#3B82F6" fill="#3B82F680"/>
        </AreaChart>
      </ResponsiveContainer>
    </div>
  );
};
export default RealtimePVChart;
