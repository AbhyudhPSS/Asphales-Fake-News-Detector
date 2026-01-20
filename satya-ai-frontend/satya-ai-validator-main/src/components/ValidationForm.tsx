import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";
import { Send, FileText, Newspaper } from "lucide-react";
import { toast } from "sonner";
import ProcessingAnimation from "./ProcessingAnimation";
import type { EvidenceSource } from "./EvidenceCard";

interface ValidationResult {
  verdict: boolean;
  reasoning: string;
  confidence: number;
  evidence: EvidenceSource[];
  factors?: string[];
}

interface ValidationFormProps {
  onResult: (result: ValidationResult) => void;
}

type InputMode = "headline" | "article";

const ValidationForm = ({ onResult }: ValidationFormProps) => {
  const [newsText, setNewsText] = useState("");
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [inputMode, setInputMode] = useState<InputMode>("headline");

  const apiBaseUrl =
    (import.meta as any).env?.VITE_API_BASE_URL?.toString?.() || "http://localhost:8000";

  const maxChars = inputMode === "headline" ? 300 : 5000;
  const charCount = newsText.length;
  const charPercentage = (charCount / maxChars) * 100;

  const getCharCountColor = () => {
    if (charPercentage > 90) return "text-destructive";
    if (charPercentage > 70) return "text-warning";
    return "text-muted-foreground";
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    if (!newsText.trim()) {
      toast.error("Please enter news text to validate");
      return;
    }

    if (charCount > maxChars) {
      toast.error(`Text exceeds maximum ${maxChars} characters`);
      return;
    }

    setIsAnalyzing(true);

    try {
      const response = await fetch(`${apiBaseUrl.replace(/\/+$/, "")}/api/v1/validate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: newsText, mode: inputMode }),
      });

      if (!response.ok) {
        let message = `Request failed (${response.status})`;
        try {
          const err = await response.json();
          message = err?.detail || message;
        } catch {
          // ignore
        }
        throw new Error(message);
      }

      const data = (await response.json()) as ValidationResult;

      // Defensive normalization in case backend returns partial fields.
      const normalized: ValidationResult = {
        verdict: Boolean((data as any)?.verdict),
        reasoning: String((data as any)?.reasoning || ""),
        confidence: Math.max(0, Math.min(1, Number((data as any)?.confidence ?? 0))),
        evidence: Array.isArray((data as any)?.evidence) ? ((data as any).evidence as EvidenceSource[]) : [],
        factors: Array.isArray((data as any)?.factors) ? ((data as any).factors as string[]) : undefined,
      };

      onResult(normalized);
      toast.success("Analysis complete");
    } catch (error) {
      const message = error instanceof Error ? error.message : "Failed to analyze news. Please try again.";
      toast.error(message);
      console.error(error);
    } finally {
      setIsAnalyzing(false);
    }
  };

  return (
    <>
      <ProcessingAnimation isProcessing={isAnalyzing} />
      <section className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="bg-card rounded-2xl shadow-card border border-border/50 p-6 sm:p-8 animate-slide-up">
          <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
            <div>
              <h2 className="text-2xl sm:text-3xl font-bold text-foreground">
                Validate News Content
              </h2>
              <p className="text-muted-foreground mt-1">
                Paste any news {inputMode === "headline" ? "headline" : "article"} below for instant AI validation
              </p>
            </div>
            
            {/* Mode Toggle */}
            <div className="flex items-center bg-muted/50 rounded-lg p-1">
              <button
                type="button"
                onClick={() => setInputMode("headline")}
                className={`flex items-center gap-2 px-4 py-2 rounded-md text-sm font-medium transition-all ${
                  inputMode === "headline"
                    ? "bg-primary text-primary-foreground shadow-sm"
                    : "text-muted-foreground hover:text-foreground"
                }`}
              >
                <FileText className="w-4 h-4" />
                Headline
              </button>
              <button
                type="button"
                onClick={() => setInputMode("article")}
                className={`flex items-center gap-2 px-4 py-2 rounded-md text-sm font-medium transition-all ${
                  inputMode === "article"
                    ? "bg-primary text-primary-foreground shadow-sm"
                    : "text-muted-foreground hover:text-foreground"
                }`}
              >
                <Newspaper className="w-4 h-4" />
                Full Article
              </button>
            </div>
          </div>
          
          <form onSubmit={handleSubmit} className="space-y-6">
            <div className="relative">
              <Textarea
                value={newsText}
                onChange={(e) => setNewsText(e.target.value)}
                placeholder={
                  inputMode === "headline"
                    ? "Enter a news headline to verify its authenticity..."
                    : "Paste the full article text here for comprehensive analysis..."
                }
                className={`${
                  inputMode === "headline" ? "min-h-[120px]" : "min-h-[250px]"
                } bg-input border-border text-foreground placeholder:text-muted-foreground resize-none focus:ring-2 focus:ring-primary transition-all`}
                disabled={isAnalyzing}
              />
              
              {/* Enhanced Character Counter */}
              <div className="absolute bottom-3 right-3 flex items-center gap-2">
                <div className="h-1.5 w-20 bg-muted rounded-full overflow-hidden">
                  <div
                    className={`h-full transition-all duration-300 ${
                      charPercentage > 90
                        ? "bg-destructive"
                        : charPercentage > 70
                        ? "bg-warning"
                        : "bg-primary"
                    }`}
                    style={{ width: `${Math.min(charPercentage, 100)}%` }}
                  />
                </div>
                <span className={`text-xs font-medium ${getCharCountColor()}`}>
                  {charCount.toLocaleString()}/{maxChars.toLocaleString()}
                </span>
              </div>
            </div>

            {/* Trust Microcopy */}
            <div className="flex items-center gap-2 text-xs text-muted-foreground">
              <div className="w-2 h-2 bg-success rounded-full animate-pulse" />
              <span>Your data is processed securely and never stored</span>
            </div>

            <Button
              type="submit"
              disabled={isAnalyzing || !newsText.trim() || charCount > maxChars}
              className="w-full bg-gradient-primary hover:opacity-90 text-primary-foreground font-semibold py-6 text-lg rounded-xl shadow-glow transition-all disabled:opacity-50"
            >
              <Send className="mr-2 h-5 w-5" />
              Validate {inputMode === "headline" ? "Headline" : "Article"}
            </Button>
          </form>
        </div>
      </section>
    </>
  );
};

export default ValidationForm;
