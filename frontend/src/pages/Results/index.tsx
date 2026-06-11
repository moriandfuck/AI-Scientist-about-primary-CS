import React, { useEffect, useState } from 'react';
import { Card, Tabs, Typography, Tag, List, Divider } from 'antd';
import { ExperimentOutlined, FileTextOutlined, ApartmentOutlined } from '@ant-design/icons';
import { ResearchResult } from '../../types';

const { Title, Paragraph, Text } = Typography;
const { TabPane } = Tabs;

const Results: React.FC = () => {
  const [result, setResult] = useState<ResearchResult | null>(null);

  useEffect(() => {
    const saved = localStorage.getItem('lastResearchResult');
    if (saved) {
      setResult(JSON.parse(saved));
    }
  }, []);

  if (!result) {
    return (
      <Card>
        <Paragraph>暂无研究结果。请先在"研究输入"页面开始研究。</Paragraph>
      </Card>
    );
  }

  return (
    <Card title="研究结果">
      <Tabs defaultActiveKey="hypothesis">
        <TabPane
          tab={
            <span>
              <ExperimentOutlined />
              假设
            </span>
          }
          key="hypothesis"
        >
          <Title level={4}>{result.hypothesis.title}</Title>
          <Divider />
          <Title level={5}>问题陈述</Title>
          <Paragraph>{result.hypothesis.problem}</Paragraph>
          <Title level={5}>理论依据</Title>
          <Paragraph>{result.hypothesis.rationale}</Paragraph>
          <Title level={5}>验证方法</Title>
          <List
            dataSource={result.hypothesis.methods}
            renderItem={(item) => <List.Item>{item}</List.Item>}
          />
          {result.hypothesis.references.length > 0 && (
            <>
              <Title level={5}>参考文献</Title>
              <List
                dataSource={result.hypothesis.references}
                renderItem={(item) => (
                  <List.Item>
                    <a href={item} target="_blank" rel="noopener noreferrer">
                      {item}
                    </a>
                  </List.Item>
                )}
              />
            </>
          )}
        </TabPane>

        <TabPane
          tab={
            <span>
              <FileTextOutlined />
              实验设计
            </span>
          }
          key="experiment"
        >
          <Title level={4}>{result.experiment.name}</Title>
          <Divider />
          <Paragraph>{result.experiment.description}</Paragraph>
          <Title level={5}>数据集</Title>
          <Paragraph>{result.experiment.dataset}</Paragraph>
          <Title level={5}>基线方法</Title>
          <List
            dataSource={result.experiment.baselines}
            renderItem={(item) => <List.Item>{item}</List.Item>}
          />
          <Title level={5}>评估指标</Title>
          <List
            dataSource={result.experiment.metrics}
            renderItem={(item) => (
              <List.Item>
                <Tag color="blue">{item}</Tag>
              </List.Item>
            )}
          />
        </TabPane>

        <TabPane
          tab={
            <span>
              <ApartmentOutlined />
              流程图
            </span>
          }
          key="flowchart"
        >
          <Title level={4}>研究流程</Title>
          <Divider />
          <Card>
            <pre style={{ whiteSpace: 'pre-wrap', fontFamily: 'monospace' }}>
              {result.flowchart}
            </pre>
          </Card>
        </TabPane>

        <TabPane tab="完整报告" key="report">
          <Title level={4}>研究报告</Title>
          <Divider />
          <Card>
            <pre style={{ whiteSpace: 'pre-wrap', fontFamily: 'monospace' }}>
              {result.report}
            </pre>
          </Card>
        </TabPane>
      </Tabs>
    </Card>
  );
};

export default Results;
