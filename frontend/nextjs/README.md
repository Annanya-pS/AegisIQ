# AegisIQ UI

A React component library for integrating the AegisIQ enterprise intelligence workspace interface into your React applications.

<div align="center" id="top">

<img src="https://github.com/Annanya-pS/AegisIQ/assets/13554167/20af8286-b386-44a5-9a83-3be1365139c3" alt="AegisIQ Logo" width="80">

####

[![GitHub Release](https://img.shields.io/github/v/release/Annanya-pS/AegisIQ?style=flat&logo=github)](https://github.com/Annanya-pS/AegisIQ)

</div>

# 🛡️ AegisIQ

**AegisIQ is an enterprise intelligence platform that decomposes complex business, regulatory, and market questions into verifiable claims, gathers multi-source evidence, validates findings, and produces confidence-scored intelligence briefs for decision-makers.**

The platform automates due-diligence and risk intelligence workflows by parallelizing evidence collection, cross-validating claims across multiple sources, and providing transparency into source quality and confidence metrics. AegisIQ addresses the challenges of manual intelligence gathering, verification gaps, and time-to-decision delays in enterprise environments.

**Our mission is to empower organizations with validated, confidence-scored intelligence that supports strategic decision-making.**


## Installation

```bash
npm install aegisiq-ui
```

## Usage

```javascript
import React from 'react';
import { GPTResearcher } from 'aegisiq-ui';

function App() {
  return (
    <div className="App">
      <GPTResearcher 
        apiUrl="http://localhost:8000"
        defaultPrompt="What are the regulatory risks for entering the European fintech market?"
        onResultsChange={(results) => console.log('Intelligence brief results:', results)}
      />
    </div>
  );
}

export default App;
```

## Advanced Usage

```javascript
import React, { useState } from 'react';
import { GPTResearcher } from 'aegisiq-ui';

function App() {
  const [results, setResults] = useState([]);

  const handleResultsChange = (newResults) => {
    setResults(newResults);
    console.log('Investigation progress:', newResults);
  };

  return (
    <div className="App">
      <h1>My Intelligence Application</h1>
      
      <GPTResearcher 
        apiUrl="http://localhost:8000"
        apiKey="your-api-key-if-needed"
        defaultPrompt="What are the compliance requirements for data processing in GDPR jurisdictions?"
        onResultsChange={handleResultsChange}
      />
      
      {/* You can use the results state elsewhere in your app */}
      <div className="results-summary">
        {results.length > 0 && (
          <p>Investigation in progress: {results.length} items processed</p>
        )}
      </div>
    </div>
  );
}

export default App;
```