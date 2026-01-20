import { CheckCircle2, XCircle, AlertCircle, ShieldCheck } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import ConfidenceMeter from "./ConfidenceMeter";
import EvidenceCard, { type EvidenceSource } from "./EvidenceCard";
import ExplanationModal from "./ExplanationModal";

interface ValidationResult {
  verdict: boolean;
  reasoning: string;
  confidence: number;
  evidence: EvidenceSource[];
  factors?: string[];
}

interface ResultsDisplayProps {
  result: ValidationResult | null;
}

const ResultsDisplay = ({ result }: ResultsDisplayProps) => {
  // Neutral state
  if (!result) {
    return (
      <section className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <Card className="border-2 border-border/50 bg-card/50 shadow-card">
          <CardContent className="py-12">
            <div className="flex flex-col items-center text-center space-y-4">
              <div className="w-16 h-16 rounded-full bg-muted/50 flex items-center justify-center">
                <ShieldCheck className="w-8 h-8 text-muted-foreground" />
              </div>
              <h3 className="text-xl font-semibold text-foreground">Ready to Verify</h3>
              <p className="text-muted-foreground max-w-md">
                Enter a news headline or article above and click "Validate" to check its authenticity using our AI-powered verification engine.
              </p>
            </div>
          </CardContent>
        </Card>
      </section>
    );
  }

  const isTrue = result.verdict;

  return (
    <section className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8 animate-fade-in">
      {/* Main Result Card */}
      <Card className={`border-2 ${isTrue ? 'border-success bg-success/5' : 'border-destructive bg-destructive/5'} shadow-card`}>
        <CardHeader className="pb-4">
          <CardTitle className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
            <div className="flex items-center gap-3 text-2xl">
              {isTrue ? (
                <>
                  <CheckCircle2 className="w-8 h-8 text-success" />
                  <span className="text-success">Likely Authentic</span>
                </>
              ) : (
                <>
                  <XCircle className="w-8 h-8 text-destructive" />
                  <span className="text-destructive">Potentially Fake</span>
                </>
              )}
            </div>
            <ExplanationModal
              verdict={result.verdict}
              reasoning={result.reasoning}
              factors={result.factors}
            />
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-6">
          {/* Confidence and Summary Row */}
          <div className="grid md:grid-cols-[auto_1fr] gap-6 items-center">
            <ConfidenceMeter confidence={result.confidence} verdict={result.verdict} />
            <div className="bg-card/50 rounded-lg p-4">
              <div className="flex items-start gap-3">
                <AlertCircle className="w-5 h-5 text-primary mt-0.5 flex-shrink-0" />
                <div>
                  <h3 className="font-semibold text-foreground mb-1">Analysis Summary</h3>
                  <p className="text-muted-foreground leading-relaxed">
                    {result.reasoning}
                  </p>
                </div>
              </div>
            </div>
          </div>

          {/* Evidence Cards */}
          {result.evidence && result.evidence.length > 0 && (
            <div className="space-y-3">
              <h3 className="font-semibold text-foreground flex items-center gap-2">
                <span>Sources & Evidence</span>
                <span className="text-xs bg-muted px-2 py-0.5 rounded-full text-muted-foreground">
                  {result.evidence.length} sources
                </span>
              </h3>
              <div className="grid gap-3">
                {result.evidence.map((evidence, index) => (
                  <EvidenceCard key={index} evidence={evidence} index={index} />
                ))}
              </div>
            </div>
          )}

          {/* Disclaimer */}
          <div className="text-sm text-muted-foreground bg-muted/30 rounded-lg p-3">
            <strong>Disclaimer:</strong> This AI analysis is provided for informational purposes only. 
            Always verify important news through multiple trusted sources before drawing conclusions.
          </div>
        </CardContent>
      </Card>
    </section>
  );
};

export default ResultsDisplay;
