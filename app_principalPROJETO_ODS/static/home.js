import { Header } from "@/components/Header";
import { HeroSection } from "@/components/HeroSection";
import { AuthSection } from "@/components/AuthSection";
import { Footer } from "@/components/Footer";

const Index = () => {
  return (
    <div className="min-h-screen bg-background">
      <Header />
      <main className="pt-16 sm:pt-20">
        <HeroSection />
        <AuthSection />
      </main>
      <Footer />
    </div>
  );
};

export default Index;
