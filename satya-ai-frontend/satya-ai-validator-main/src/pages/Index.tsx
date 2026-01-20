import { useState } from "react";
import Hero from "@/components/Hero";
import ValidationForm from "@/components/ValidationForm";
import ResultsDisplay from "@/components/ResultsDisplay";
import MetricsDashboard from "@/components/MetricsDashboard";
import type { EvidenceSource } from "@/components/EvidenceCard";

interface ValidationResult {
  verdict: boolean;
  reasoning: string;
  confidence: number;
  evidence: EvidenceSource[];
  factors?: string[];
}

const Index = () => {
  const [result, setResult] = useState<ValidationResult | null>(null);

  const handleResult = (newResult: ValidationResult) => {
    setResult(newResult);
    // Smooth scroll to results
    setTimeout(() => {
      const resultsElement = document.getElementById("results");
      resultsElement?.scrollIntoView({ behavior: "smooth", block: "center" });
    }, 100);
  };

  return (
    <div className="min-h-screen bg-background">
      <Hero />
      <ValidationForm onResult={handleResult} />
      <div id="results">
        <ResultsDisplay result={result} />
      </div>
      <MetricsDashboard />
    </div>
  );
};

export default Index;
