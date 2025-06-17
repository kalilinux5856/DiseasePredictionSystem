import React from 'react';
import SymptomForm from './components/SymptomForm';
import './styles.css';


function App() {
    return (
        <div className="container">
            <h1>Disease Prediction System</h1>
            <SymptomForm />
        </div>
    );
}

export default App;
