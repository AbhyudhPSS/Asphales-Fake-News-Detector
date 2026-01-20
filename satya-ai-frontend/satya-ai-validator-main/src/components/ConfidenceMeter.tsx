interface ConfidenceMeterProps {
  confidence: number;
  verdict: boolean | null;
}

const ConfidenceMeter = ({ confidence, verdict }: ConfidenceMeterProps) => {
  const percentage = Math.round(confidence * 100);
  const circumference = 2 * Math.PI * 45;
  const strokeDashoffset = circumference - (confidence * circumference);
  
  const getColor = () => {
    if (verdict === null) return "text-muted-foreground";
    return verdict ? "text-success" : "text-destructive";
  };

  const getStrokeColor = () => {
    if (verdict === null) return "hsl(var(--muted-foreground))";
    return verdict ? "hsl(var(--success))" : "hsl(var(--destructive))";
  };

  return (
    <div className="relative w-32 h-32 mx-auto">
      <svg className="w-full h-full transform -rotate-90" viewBox="0 0 100 100">
        {/* Background circle */}
        <circle
          cx="50"
          cy="50"
          r="45"
          fill="none"
          stroke="hsl(var(--muted))"
          strokeWidth="8"
        />
        {/* Progress circle */}
        <circle
          cx="50"
          cy="50"
          r="45"
          fill="none"
          stroke={getStrokeColor()}
          strokeWidth="8"
          strokeLinecap="round"
          strokeDasharray={circumference}
          strokeDashoffset={strokeDashoffset}
          className="transition-all duration-1000 ease-out"
        />
      </svg>
      <div className="absolute inset-0 flex flex-col items-center justify-center">
        <span className={`text-2xl font-bold ${getColor()}`}>{percentage}%</span>
        <span className="text-xs text-muted-foreground">Confidence</span>
      </div>
    </div>
  );
};

export default ConfidenceMeter;
