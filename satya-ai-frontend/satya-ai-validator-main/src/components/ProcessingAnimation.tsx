import { Loader2, Search, Database, Brain, CheckCircle } from "lucide-react";
import { useEffect, useState } from "react";

interface ProcessingAnimationProps {
  isProcessing: boolean;
}

const steps = [
  { icon: Search, label: "Analyzing content..." },
  { icon: Database, label: "Cross-referencing sources..." },
  { icon: Brain, label: "AI verification in progress..." },
  { icon: CheckCircle, label: "Finalizing results..." },
];

const ProcessingAnimation = ({ isProcessing }: ProcessingAnimationProps) => {
  const [currentStep, setCurrentStep] = useState(0);

  useEffect(() => {
    if (!isProcessing) {
      setCurrentStep(0);
      return;
    }

    const interval = setInterval(() => {
      setCurrentStep((prev) => (prev + 1) % steps.length);
    }, 600);

    return () => clearInterval(interval);
  }, [isProcessing]);

  if (!isProcessing) return null;

  return (
    <div className="fixed inset-0 bg-background/80 backdrop-blur-sm z-50 flex items-center justify-center animate-fade-in">
      <div className="bg-card border border-border rounded-2xl p-8 shadow-card max-w-sm w-full mx-4">
        <div className="flex flex-col items-center space-y-6">
          {/* Animated rings */}
          <div className="relative w-24 h-24">
            <div className="absolute inset-0 border-4 border-primary/20 rounded-full" />
            <div className="absolute inset-0 border-4 border-transparent border-t-primary rounded-full animate-spin" />
            <div className="absolute inset-2 border-4 border-transparent border-t-primary/60 rounded-full animate-spin" style={{ animationDirection: "reverse", animationDuration: "1.5s" }} />
            <div className="absolute inset-0 flex items-center justify-center">
              <Loader2 className="w-8 h-8 text-primary animate-spin" />
            </div>
          </div>

          {/* Step indicators */}
          <div className="space-y-3 w-full">
            {steps.map((step, index) => {
              const Icon = step.icon;
              const isActive = index === currentStep;
              const isPast = index < currentStep;

              return (
                <div
                  key={index}
                  className={`flex items-center gap-3 px-4 py-2 rounded-lg transition-all duration-300 ${
                    isActive
                      ? "bg-primary/10 text-primary"
                      : isPast
                      ? "text-success"
                      : "text-muted-foreground"
                  }`}
                >
                  <Icon className={`w-4 h-4 ${isActive ? "animate-pulse" : ""}`} />
                  <span className="text-sm font-medium">{step.label}</span>
                </div>
              );
            })}
          </div>

          {/* Trust message */}
          <p className="text-xs text-muted-foreground text-center">
            Powered by advanced AI verification technology
          </p>
        </div>
      </div>
    </div>
  );
};

export default ProcessingAnimation;
