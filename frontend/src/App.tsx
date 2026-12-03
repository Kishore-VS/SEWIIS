import React, { useState } from 'react';
import { Sidebar } from './components/Sidebar';
import { Header } from './components/Header';
import { ExecutiveOverview } from './views/ExecutiveOverview';
import { StudentExplorer } from './views/StudentExplorer';
import { InterventionCenter } from './views/InterventionCenter';
import { ResourceOptimizerView } from './views/ResourceOptimizerView';
import { SchoolsView } from './views/SchoolsView';
import { ModelBenchmarkView } from './views/ModelBenchmarkView';
import { FairnessAuditView } from './views/FairnessAuditView';
import { StudentProfileModal } from './views/StudentProfileModal';

export function App() {
  const [currentTab, setCurrentTab] = useState('overview');
  const [selectedStudentId, setSelectedStudentId] = useState<string | null>(null);

  const getHeaderInfo = () => {
    switch (currentTab) {
      case 'overview':
        return { title: 'Executive Overview', subtitle: 'District dropout risk analytics, intervention reach, and priority drivers' };
      case 'students':
        return { title: 'Student Explorer & Risk Profiles', subtitle: 'Granular student caseload, calibrated risk scores, and XAI factors' };
      case 'interventions':
        return { title: 'Intervention Prioritization Center', subtitle: 'Targeted support matching, eligibility rules, and caseload management' };
      case 'optimizer':
        return { title: 'Resource Allocation Optimizer', subtitle: 'Multi-budget constrained optimization maximizing student retention' };
      case 'schools':
        return { title: 'Schools & District Analysis', subtitle: 'Hierarchical school context, resource indices, and institutional profiles' };
      case 'models':
        return { title: 'Model Benchmarking & XAI Suite', subtitle: 'Empirical model leaderboard, reliability curves, and Top-K metrics' };
      case 'fairness':
        return { title: 'Fairness & Data Quality Auditing', subtitle: 'Aequitas demographic parity audit and data pre-flight logs' };
      default:
        return { title: 'Student Early Warning System', subtitle: 'Educational Decision Support' };
    }
  };

  const headerInfo = getHeaderInfo();

  return (
    <div className="flex h-screen w-screen overflow-hidden bg-[#ebf0f7] text-slate-800 antialiased">
      <Sidebar currentTab={currentTab} setCurrentTab={setCurrentTab} />

      <div className="flex-1 flex flex-col min-w-0 overflow-hidden">
        <Header title={headerInfo.title} subtitle={headerInfo.subtitle} />

        <main className="flex-1 overflow-y-auto p-8">
          <div className="max-w-7xl mx-auto transition-all duration-300">
            {currentTab === 'overview' && (
              <ExecutiveOverview onNavigateToStudents={() => setCurrentTab('students')} />
            )}
            {currentTab === 'students' && <StudentExplorer />}
            {currentTab === 'interventions' && (
              <InterventionCenter onSelectStudent={(id) => setSelectedStudentId(id)} />
            )}
            {currentTab === 'optimizer' && <ResourceOptimizerView />}
            {currentTab === 'schools' && (
              <SchoolsView onFilterBySchool={(schId) => setCurrentTab('students')} />
            )}
            {currentTab === 'models' && <ModelBenchmarkView />}
            {currentTab === 'fairness' && <FairnessAuditView />}
          </div>
        </main>
      </div>

      {selectedStudentId && (
        <StudentProfileModal
          studentId={selectedStudentId}
          onClose={() => setSelectedStudentId(null)}
        />
      )}
    </div>
  );
}

export default App;
