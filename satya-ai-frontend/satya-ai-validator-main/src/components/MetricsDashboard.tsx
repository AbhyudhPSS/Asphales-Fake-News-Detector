import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Activity, Target, TrendingUp, Zap } from "lucide-react";

const MetricsDashboard = () => {
  // Mock metrics - replace with real backend data
  const metrics = {
    accuracy: 94.2,
    precision: 92.8,
    recall: 95.1,
    f1Score: 93.9
  };

  const confusionMatrix = {
    truePositive: 1847,
    falsePositive: 123,
    trueNegative: 1923,
    falseNegative: 107
  };

  return (
    <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
      <div className="text-center mb-12">
        <h2 className="text-3xl sm:text-4xl font-bold text-foreground mb-4">
          Model Performance
        </h2>
        <p className="text-muted-foreground max-w-2xl mx-auto">
          Real-time metrics from our AI validation engine trained on thousands of verified news sources
        </p>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <Card className="bg-gradient-card border-border/50 shadow-card hover:shadow-glow transition-shadow">
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-muted-foreground">
              Accuracy
            </CardTitle>
            <Target className="w-4 h-4 text-primary" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-foreground">{metrics.accuracy}%</div>
            <p className="text-xs text-muted-foreground mt-1">Overall correctness</p>
          </CardContent>
        </Card>

        <Card className="bg-gradient-card border-border/50 shadow-card hover:shadow-glow transition-shadow">
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-muted-foreground">
              Precision
            </CardTitle>
            <Zap className="w-4 h-4 text-primary" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-foreground">{metrics.precision}%</div>
            <p className="text-xs text-muted-foreground mt-1">Positive prediction accuracy</p>
          </CardContent>
        </Card>

        <Card className="bg-gradient-card border-border/50 shadow-card hover:shadow-glow transition-shadow">
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-muted-foreground">
              Recall
            </CardTitle>
            <Activity className="w-4 h-4 text-primary" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-foreground">{metrics.recall}%</div>
            <p className="text-xs text-muted-foreground mt-1">True positive rate</p>
          </CardContent>
        </Card>

        <Card className="bg-gradient-card border-border/50 shadow-card hover:shadow-glow transition-shadow">
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-muted-foreground">
              F1 Score
            </CardTitle>
            <TrendingUp className="w-4 h-4 text-primary" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-foreground">{metrics.f1Score}%</div>
            <p className="text-xs text-muted-foreground mt-1">Harmonic mean</p>
          </CardContent>
        </Card>
      </div>

      <Card className="bg-gradient-card border-border/50 shadow-card">
        <CardHeader>
          <CardTitle className="text-xl text-foreground">Confusion Matrix</CardTitle>
          <p className="text-sm text-muted-foreground">Model classification breakdown</p>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-2 gap-4">
            <div className="bg-success/10 border border-success/30 rounded-lg p-6 text-center">
              <div className="text-3xl font-bold text-success mb-1">
                {confusionMatrix.truePositive}
              </div>
              <div className="text-sm text-muted-foreground">True Positives</div>
              <div className="text-xs text-muted-foreground/70 mt-1">Correctly identified as authentic</div>
            </div>
            
            <div className="bg-destructive/10 border border-destructive/30 rounded-lg p-6 text-center">
              <div className="text-3xl font-bold text-destructive mb-1">
                {confusionMatrix.falsePositive}
              </div>
              <div className="text-sm text-muted-foreground">False Positives</div>
              <div className="text-xs text-muted-foreground/70 mt-1">Incorrectly marked as authentic</div>
            </div>
            
            <div className="bg-success/10 border border-success/30 rounded-lg p-6 text-center">
              <div className="text-3xl font-bold text-success mb-1">
                {confusionMatrix.trueNegative}
              </div>
              <div className="text-sm text-muted-foreground">True Negatives</div>
              <div className="text-xs text-muted-foreground/70 mt-1">Correctly identified as fake</div>
            </div>
            
            <div className="bg-destructive/10 border border-destructive/30 rounded-lg p-6 text-center">
              <div className="text-3xl font-bold text-destructive mb-1">
                {confusionMatrix.falseNegative}
              </div>
              <div className="text-sm text-muted-foreground">False Negatives</div>
              <div className="text-xs text-muted-foreground/70 mt-1">Incorrectly marked as fake</div>
            </div>
          </div>
        </CardContent>
      </Card>
    </section>
  );
};

export default MetricsDashboard;
