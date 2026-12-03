export interface FactorDetail {
  feature: string;
  display_name: string;
  value: number;
  population_mean: number;
  attribution_weight: number;
  direction: string;
  summary: string;
}

export interface RecommendationItem {
  category: string;
  title: string;
  description: string;
  match_score: number;
  estimated_cost: number;
  capacity_type: string;
  trigger_reasons: string[];
}

export interface StudentSummary {
  student_id: string;
  school_id: string;
  gender: string;
  ethnicity: string;
  socioeconomic_status: string;
  cutoff_year: number;
  predicted_risk: number;
  risk_band: 'LOW' | 'MODERATE' | 'ELEVATED' | 'HIGH' | 'CRITICAL';
  urgency_score: number;
  urgency_band: 'LOW' | 'MODERATE' | 'HIGH' | 'CRITICAL';
  action_window: string;
  explanation_text: string;
  gpa_current: number;
  attendance_rate_current: number;
  failed_courses: number;
  suspensions: number;
  top_risk_factors: FactorDetail[];
  top_protective_factors: FactorDetail[];
  recommendations: RecommendationItem[];
}

export interface StudentListResponse {
  total_count: number;
  page: number;
  page_size: number;
  students: StudentSummary[];
}

export interface SchoolSummary {
  school_id: string;
  name: string;
  region: string;
  urban_rural: string;
  student_count: number;
  teacher_count: number;
  resource_index: number;
  elevated_risk_count: number;
  urgent_count: number;
  avg_risk: number;
  avg_attendance: number;
  avg_gpa: number;
}

export interface DistrictSummary {
  total_students: number;
  total_schools: number;
  elevated_risk_students: number;
  urgent_students: number;
  average_district_risk: number;
  risk_distribution: Record<string, number>;
  urgency_distribution: Record<string, number>;
  top_district_risk_drivers: Array<{ driver: string; affected_students: number; percentage: number }>;
  champion_model_name: string;
  champion_model_prec_10: number;
}

export interface OptimizationResponse {
  total_students_evaluated: number;
  total_budget_limit: number;
  naive_strategy: {
    students_served: number;
    budget_spent: number;
    expected_dropouts_prevented: number;
    cost_per_prevented_dropout: number;
    remaining_capacities: Record<string, number>;
  };
  optimized_strategy: {
    students_served: number;
    budget_spent: number;
    expected_dropouts_prevented: number;
    cost_per_prevented_dropout: number;
    efficiency_gain_percent: number;
    remaining_capacities: Record<string, number>;
  };
  allocated_students_sample: any[];
}

export interface ModelLeaderboardEntry {
  model_name: string;
  roc_auc: number;
  pr_auc: number;
  f1_score: number;
  precision: number;
  recall: number;
  precision_at_5: number;
  recall_at_5: number;
  lift_at_5: number;
  precision_at_10: number;
  recall_at_10: number;
  lift_at_10: number;
  precision_at_20: number;
  recall_at_20: number;
  lift_at_20: number;
  brier_score: number;
  expected_calibration_error: number;
  capacity_curve: Array<{ capacity_percent: number; students_reached: number; dropouts_caught: number; precision: number; recall: number }>;
  reliability_curve: Array<{ mean_predicted_prob: number; fraction_of_positives: number }>;
}
