export interface Hypothesis {
  id?: string;
  title: string;
  problem: string;
  rationale: string;
  methods: string[];
  expected_results?: string;
  references: string[];
  created_at?: string;
}

export interface Experiment {
  id?: string;
  hypothesis_id: string;
  name: string;
  description: string;
  dataset: string;
  baselines: string[];
  metrics: string[];
  implementation?: string;
}

export interface ResearchPlan {
  id?: string;
  hypothesis_id: string;
  title?: string;
  abstract?: string;
  steps: string[];
  metrics: string[];
  expected_outcomes?: string;
}

export interface Literature {
  id?: string;
  title: string;
  authors: string[];
  abstract: string;
  url: string;
  source: string;
  retrieved_at?: string;
}

export interface ResearchResult {
  hypothesis: Hypothesis;
  experiment: Experiment;
  plan: ResearchPlan;
  literature: Literature[];
  report: string;
  flowchart: string;
}

export interface ResearchRequest {
  query: string;
  domain?: string;
  github_token?: string;
}
