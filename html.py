<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>无敌暴龙战士 - 个人主页</title>
    <style>
        :root {
            --primary-color: #8b0000;
            --secondary-color: #2c3e50;
            --accent-color: #ff8c00;
            --light-color: #f8f9fa;
            --dark-color: #1a1a1a;
            --text-color: #e0e0e0;
            --border-radius: 8px;
            --box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
        }
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        
        body {
            background: linear-gradient(135deg, #1a1a2e, #16213e);
            color: var(--text-color);
            line-height: 1.6;
            min-height: 100vh;
        }
        
        .container {
            display: flex;
            min-height: 100vh;
            max-width: 1600px;
            margin: 0 auto;
            box-shadow: var(--box-shadow);
        }
        
        /* 侧边栏样式 */
        .sidebar {
            width: 300px;
            background: linear-gradient(180deg, var(--secondary-color), var(--dark-color));
            padding: 30px 20px;
            display: flex;
            flex-direction: column;
            position: relative;
            overflow: hidden;
        }
        
        .sidebar::before {
            content: "";
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100" opacity="0.05"><path d="M20,20 L80,20 L80,80 L20,80 Z" stroke="white" fill="none" stroke-width="2"/><path d="M30,30 L70,30 L70,70 L30,70 Z" stroke="white" fill="none" stroke-width="1"/></svg>');
            z-index: 0;
        }
        
        .profile {
            text-align: center;
            margin-bottom: 30px;
            position: relative;
            z-index: 1;
        }
        
        .avatar {
            width: 150px;
            height: 150px;
            border-radius: 50%;
            object-fit: cover;
            border: 4px solid var(--accent-color);
            margin-bottom: 15px;
            box-shadow: 0 0 15px rgba(255, 140, 0, 0.5);
        }
        
        .name {
            font-size: 1.8rem;
            font-weight: 700;
            margin-bottom: 5px;
            color: var(--accent-color);
            text-shadow: 0 0 10px rgba(255, 140, 0, 0.5);
        }
        
        .title {
            font-size: 1rem;
            opacity: 0.8;
            margin-bottom: 15px;
        }
        
        .tagline {
            font-style: italic;
            font-size: 0.9rem;
            color: #aaa;
            margin-bottom: 20px;
        }
        
        .stats {
            display: flex;
            justify-content: space-around;
            margin-bottom: 30px;
            position: relative;
            z-index: 1;
        }
        
        .stat {
            text-align: center;
        }
        
        .stat-value {
            font-size: 1.5rem;
            font-weight: 700;
            color: var(--accent-color);
        }
        
        .stat-label {
            font-size: 0.8rem;
            opacity: 0.7;
        }
        
        .nav-links {
            list-style: none;
            margin-top: 20px;
            position: relative;
            z-index: 1;
        }
        
        .nav-links li {
            margin-bottom: 10px;
        }
        
        .nav-links a {
            display: flex;
            align-items: center;
            padding: 12px 15px;
            color: var(--text-color);
            text-decoration: none;
            border-radius: var(--border-radius);
            transition: all 0.3s ease;
            background-color: rgba(255, 255, 255, 0.05);
        }
        
        .nav-links a:hover, .nav-links a.active {
            background-color: rgba(255, 140, 0, 0.2);
            transform: translateX(5px);
        }
        
        .nav-links i {
            margin-right: 10px;
            font-size: 1.2rem;
            color: var(--accent-color);
        }
        
        /* 主内容区样式 */
        .main-content {
            flex: 1;
            padding: 30px;
            overflow-y: auto;
            background-color: rgba(26, 26, 46, 0.8);
        }
        
        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 30px;
            padding-bottom: 15px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .greeting h1 {
            font-size: 1.8rem;
            color: var(--accent-color);
        }
        
        .date-display {
            font-size: 1rem;
      
