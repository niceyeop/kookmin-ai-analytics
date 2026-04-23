import React, { useEffect, useState } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

const ReporterRanking: React.FC = () => {
  const [data, setData] = useState<any[]>([]);
  const [days, setDays] = useState(7);

  useEffect(() => {
    fetch(`/api/v1/reporter/ranking?days=${days}`)
      .then(r=>r.json()).then(j=>{if(j.success) setData(j.data.slice(0,15));}).catch(console.error);
  }, [days]);

  return (
    <div style={{background:'#fff',borderRadius:12,padding:20}}>
      <div style={{display:'flex',justifyContent:'space-between',marginBottom:16}}>
        <h3 style={{margin:0}}>기자별 성과 랭킹</h3>
        <select value={days} onChange={e=>setDays(Number(e.target.value))}
          style={{padding:'6px 12px',borderRadius:6,border:'1px solid #e2e8f0'}}>
          <option value={1}>오늘</option><option value={7}>이번 주</option><option value={30}>이번 달</option>
        </select>
      </div>
      <ResponsiveContainer width="100%" height={400}>
        <BarChart data={data} layout="vertical" margin={{left:80}}>
          <CartesianGrid strokeDasharray="3 3"/><XAxis type="number"/><YAxis type="category" dataKey="reporter_name" width={70}/>
          <Tooltip/><Bar dataKey="total_pv" fill="#3b82f6" radius={[0,4,4,0]}/>
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
};
export default ReporterRanking;
