import React, { useEffect, useState } from 'react';
import { Card, List, Typography, Empty, Button, Tag } from 'antd';
import { useNavigate } from 'react-router-dom';
import { ResearchResult } from '../../types';

const { Title, Paragraph, Text } = Typography;

interface HistoryItem {
  id: string;
  query: string;
  domain: string;
  timestamp: string;
  result: ResearchResult;
}

const History: React.FC = () => {
  const [history, setHistory] = useState<HistoryItem[]>([]);
  const navigate = useNavigate();

  useEffect(() => {
    const saved = localStorage.getItem('researchHistory');
    if (saved) {
      setHistory(JSON.parse(saved));
    }
  }, []);

  const viewResult = (item: HistoryItem) => {
    localStorage.setItem('lastResearchResult', JSON.stringify(item.result));
    navigate('/results');
  };

  if (history.length === 0) {
    return (
      <Card>
        <Empty description="暂无历史记录">
          <Button type="primary" onClick={() => navigate('/')}>
            开始研究
          </Button>
        </Empty>
      </Card>
    );
  }

  return (
    <Card title="历史记录">
      <List
        itemLayout="horizontal"
        dataSource={history}
        renderItem={(item) => (
          <List.Item
            actions={[
              <Button type="link" onClick={() => viewResult(item)}>
                查看详情
              </Button>,
            ]}
          >
            <List.Item.Meta
              title={item.query}
              description={
                <>
                  <Tag color="blue">{item.domain}</Tag>
                  <Text type="secondary">{new Date(item.timestamp).toLocaleString()}</Text>
                </>
              }
            />
          </List.Item>
        )}
      />
    </Card>
  );
};

export default History;
