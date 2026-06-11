import React from 'react';
import { Layout as AntLayout, Menu } from 'antd';
import { HomeOutlined, ExperimentOutlined, HistoryOutlined } from '@ant-design/icons';
import { useNavigate, useLocation } from 'react-router-dom';

const { Header, Content, Footer } = AntLayout;

interface LayoutProps {
  children: React.ReactNode;
}

const AppLayout: React.FC<LayoutProps> = ({ children }) => {
  const navigate = useNavigate();
  const location = useLocation();

  const menuItems = [
    {
      key: '/',
      icon: <HomeOutlined />,
      label: '研究输入',
    },
    {
      key: '/results',
      icon: <ExperimentOutlined />,
      label: '结果展示',
    },
    {
      key: '/history',
      icon: <HistoryOutlined />,
      label: '历史记录',
    },
  ];

  return (
    <AntLayout style={{ minHeight: '100vh' }}>
      <Header style={{ display: 'flex', alignItems: 'center' }}>
        <div style={{ color: 'white', fontSize: '20px', fontWeight: 'bold', marginRight: '24px' }}>
          AI Scientist
        </div>
        <Menu
          theme="dark"
          mode="horizontal"
          selectedKeys={[location.pathname]}
          items={menuItems}
          onClick={({ key }) => navigate(key)}
        />
      </Header>
      <Content style={{ padding: '24px 50px' }}>
        {children}
      </Content>
      <Footer style={{ textAlign: 'center' }}>
        AI Scientist ©2026 基于 MiMo 大模型
      </Footer>
    </AntLayout>
  );
};

export default AppLayout;
