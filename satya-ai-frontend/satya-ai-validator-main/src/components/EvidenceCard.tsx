import { ExternalLink, CheckCircle2, XCircle, AlertCircle } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";

interface EvidenceSource {
  title: string;
  source: string;
  url?: string;
  relevance: "supports" | "contradicts" | "neutral";
  snippet: string;
}

interface EvidenceCardProps {
  evidence: EvidenceSource;
  index: number;
}

const EvidenceCard = ({ evidence, index }: EvidenceCardProps) => {
  const getRelevanceIcon = () => {
    switch (evidence.relevance) {
      case "supports":
        return <CheckCircle2 className="w-4 h-4 text-success" />;
      case "contradicts":
        return <XCircle className="w-4 h-4 text-destructive" />;
      default:
        return <AlertCircle className="w-4 h-4 text-muted-foreground" />;
    }
  };

  const getRelevanceBadge = () => {
    const baseClasses = "text-xs px-2 py-0.5 rounded-full font-medium";
    switch (evidence.relevance) {
      case "supports":
        return `${baseClasses} bg-success/20 text-success`;
      case "contradicts":
        return `${baseClasses} bg-destructive/20 text-destructive`;
      default:
        return `${baseClasses} bg-muted text-muted-foreground`;
    }
  };

  return (
    <Card 
      className="bg-card/50 border-border/50 hover:border-primary/30 transition-all duration-300 animate-fade-in"
      style={{ animationDelay: `${index * 100}ms` }}
    >
      <CardContent className="p-4">
        <div className="flex items-start justify-between gap-3">
          <div className="flex items-start gap-3 flex-1 min-w-0">
            {getRelevanceIcon()}
            <div className="flex-1 min-w-0">
              <h4 className="font-medium text-foreground text-sm truncate">
                {evidence.title}
              </h4>
              <p className="text-xs text-primary/80 mt-0.5">{evidence.source}</p>
              <p className="text-xs text-muted-foreground mt-2 line-clamp-2">
                {evidence.snippet}
              </p>
            </div>
          </div>
          <div className="flex flex-col items-end gap-2">
            <span className={getRelevanceBadge()}>
              {evidence.relevance}
            </span>
            {evidence.url && (
              <a
                href={evidence.url}
                target="_blank"
                rel="noopener noreferrer"
                className="text-muted-foreground hover:text-primary transition-colors"
              >
                <ExternalLink className="w-4 h-4" />
              </a>
            )}
          </div>
        </div>
      </CardContent>
    </Card>
  );
};

export default EvidenceCard;
export type { EvidenceSource };
