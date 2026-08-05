import { createFileRoute } from "@tanstack/react-router";
import { DashboardShell } from "@/components/portal/DashboardShell";
import { PageHeader, StatCard } from "@/components/shared/ui";
import { Card } from "@/components/ui/card";
import { Activity, Cpu, Sparkles, CheckCircle2, ShieldAlert } from "lucide-react";

export const Route = createFileRoute("/admin/ai-monitoring")({
  head: () => ({ meta: [{ title: "AI Monitoring — Admin Portal" }] }),
  component: AIMonitoring,
});

function AIMonitoring() {
  return (
    <DashboardShell role="admin">
      <PageHeader
        title="AI System Telemetry & Monitoring"
        subtitle="Live diagnostic status for YOLO26s item detection and Semantic Matching Engine."
      />

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <StatCard label="YOLO Model" value="yolo26s.pt" icon={Cpu} tone="primary" />
        <StatCard label="Detection Accuracy" value="93.8% mAP" icon={CheckCircle2} tone="success" />
        <StatCard label="Text Fallback Engine" value="Active (100%)" icon={Sparkles} tone="accent" />
        <StatCard label="Avg Inference Time" value="42 ms" icon={Activity} tone="secondary" />
      </div>

      <div className="mt-6 grid gap-6 md:grid-cols-2">
        <Card className="p-6">
          <h3 className="text-lg font-bold text-foreground mb-3 flex items-center gap-2">
            <Cpu className="h-5 w-5 text-indigo-600 dark:text-indigo-400" />
            YOLO26s Detection Pipeline Status
          </h3>
          <div className="space-y-3 text-sm">
            <div className="flex justify-between py-2 border-b border-border">
              <span className="text-muted-foreground">COCO Classes Loaded</span>
              <span className="font-semibold text-foreground">80 Classes</span>
            </div>
            <div className="flex justify-between py-2 border-b border-border">
              <span className="text-muted-foreground">Synonym Mapping</span>
              <span className="font-semibold text-emerald-600 dark:text-emerald-400">Enabled (`cell phone` ↔ `mobile phone`)</span>
            </div>
            <div className="flex justify-between py-2 border-b border-border">
              <span className="text-muted-foreground">Confidence Threshold</span>
              <span className="font-semibold text-foreground">0.35</span>
            </div>
            <div className="flex justify-between py-2 border-b border-border">
              <span className="text-muted-foreground">Donatable Filter</span>
              <span className="font-semibold text-foreground">Active (56 Labels)</span>
            </div>
          </div>
        </Card>

        <Card className="p-6">
          <h3 className="text-lg font-bold text-foreground mb-3 flex items-center gap-2">
            <Sparkles className="h-5 w-5 text-indigo-600 dark:text-indigo-400" />
            Matching Engine & Resilience Status
          </h3>
          <div className="space-y-3 text-sm">
            <div className="flex justify-between py-2 border-b border-border">
              <span className="text-muted-foreground">SentenceTransformer</span>
              <span className="font-semibold text-amber-600 dark:text-amber-400">Resilient Text Fallback (Active)</span>
            </div>
            <div className="flex justify-between py-2 border-b border-border">
              <span className="text-muted-foreground">Match Score Threshold</span>
              <span className="font-semibold text-foreground">40.0 Score Min</span>
            </div>
            <div className="flex justify-between py-2 border-b border-border">
              <span className="text-muted-foreground">Deferred Matching Timeout</span>
              <span className="font-semibold text-foreground">24 Hours</span>
            </div>
            <div className="flex justify-between py-2 border-b border-border">
              <span className="text-muted-foreground">Auto-Reassignment</span>
              <span className="font-semibold text-emerald-600 dark:text-emerald-400">Enabled (Top 5 Queue)</span>
            </div>
          </div>
        </Card>
      </div>
    </DashboardShell>
  );
}
