import { Shield } from "lucide-react";

const Hero = () => {
  return (
    <section className="relative overflow-hidden bg-gradient-hero py-20 px-4 sm:px-6 lg:px-8">
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_30%_20%,hsl(188_95%_42%/0.1),transparent_50%)]" />
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_70%_80%,hsl(188_95%_42%/0.08),transparent_50%)]" />
      
      <div className="relative max-w-7xl mx-auto text-center animate-fade-in">
        <div className="inline-flex items-center justify-center w-20 h-20 rounded-full bg-primary/10 mb-6 shadow-glow">
          <Shield className="w-10 h-10 text-primary" />
        </div>
        
        <h1 className="text-5xl sm:text-6xl lg:text-7xl font-bold text-foreground mb-6 tracking-tight">
          Asphales <span className="text-primary">Fake News Detector</span>
        </h1>
        
        <p className="text-xl sm:text-2xl text-muted-foreground mb-4 max-w-3xl mx-auto">
          AI-Powered News Validation Engine
        </p>
        
        <p className="text-base sm:text-lg text-muted-foreground/80 max-w-2xl mx-auto">
          Leverage advanced machine learning to instantly verify news authenticity. 
          Protect yourself from misinformation with AI-powered truth detection.
        </p>
      </div>
    </section>
  );
};

export default Hero;
