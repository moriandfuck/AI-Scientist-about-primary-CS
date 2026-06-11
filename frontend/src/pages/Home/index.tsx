import React, { useState } from 'react';
import { Form, Input, Select, Button, Card, message } from 'antd';
import { useNavigate } from 'react-router-dom';
import { conductResearch } from '../../services/api';

const { TextArea } = Input;
const { Option } = Select;

const Home: React.FC = () => {
  const [form] = Form.useForm();
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const onFinish = async (values: any) => {
    setLoading(true);
    try {
      const result = await conductResearch({
        query: values.query,
        domain: values.domain,
        github_token: values.github_token || undefined,
      });
      
      localStorage.setItem('lastResearchResult', JSON.stringify(result));
      message.success('研究完成！');
      navigate('/results');
    } catch (error) {
      message.error('研究失败，请重试');
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <Card title="开始研究" style={{ maxWidth: 800, margin: '0 auto' }}>
      <Form
        form={form}
        layout="vertical"
        onFinish={onFinish}
        initialValues={{ domain: 'computer science' }}
      >
        <Form.Item
          name="query"
          label="研究问题"
          rules={[{ required: true, message: '请输入研究问题' }]}
        >
          <TextArea
            rows={4}
            placeholder="例如：transformer attention mechanism optimization"
          />
        </Form.Item>

        <Form.Item
          name="domain"
          label="研究领域"
          rules={[{ required: true, message: '请选择研究领域' }]}
        >
          <Select>
            <Option value="computer science">计算机科学</Option>
            <Option value="biology">生物学</Option>
            <Option value="physics">物理学</Option>
            <Option value="chemistry">化学</Option>
            <Option value="medicine">医学</Option>
            <Option value="other">其他</Option>
          </Select>
        </Form.Item>

        <Form.Item name="github_token" label="GitHub Token (可选)">
          <Input.Password placeholder="用于搜索 GitHub 仓库" />
        </Form.Item>

        <Form.Item>
          <Button type="primary" htmlType="submit" loading={loading} block>
            开始研究
          </Button>
        </Form.Item>
      </Form>
    </Card>
  );
};

export default Home;
