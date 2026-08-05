import { createFileRoute } from "@tanstack/react-router";
import { useState } from "react";
import { DashboardShell } from "@/components/portal/DashboardShell";
import { PageHeader } from "@/components/shared/ui";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Save } from "lucide-react";
import { toast } from "sonner";

export const Route = createFileRoute("/admin/settings")({
  head: () => ({ meta: [{ title: "System Settings — Admin Portal" }] }),
  component: AdminSettings,
});

function AdminSettings() {
  const [minMatchScore, setMinMatchScore] = useState("40.0");
  const [reservationHours, setReservationHours] = useState("24");
  const [semanticThreshold, setSemanticThreshold] = useState("0.65");

  const handleSave = (e: React.FormEvent) => {
    e.preventDefault();
    toast.success("System configuration settings updated successfully!");
  };

  return (
    <DashboardShell role="admin">
      <PageHeader
        title="Platform Configuration Settings"
        subtitle="Manage global matching thresholds, timeouts, and system parameters."
      />

      <Card className="max-w-2xl p-6">
        <form onSubmit={handleSave} className="space-y-6">
          <div className="space-y-2">
            <Label>Minimum Match Score Threshold</Label>
            <Input
              value={minMatchScore}
              onChange={(e) => setMinMatchScore(e.target.value)}
              placeholder="40.0"
            />
            <p className="text-xs text-muted-foreground">Minimum score required for a match card to be created for donors.</p>
          </div>

          <div className="space-y-2">
            <Label>Deferred Reservation Timeout (Hours)</Label>
            <Input
              value={reservationHours}
              onChange={(e) => setReservationHours(e.target.value)}
              placeholder="24"
            />
            <p className="text-xs text-muted-foreground">Time allowed for an NGO to confirm a reservation before auto-transferring to the next NGO.</p>
          </div>

          <div className="space-y-2">
            <Label>Semantic Similarity Cutoff</Label>
            <Input
              value={semanticThreshold}
              onChange={(e) => setSemanticThreshold(e.target.value)}
              placeholder="0.65"
            />
            <p className="text-xs text-muted-foreground">Cosine similarity cutoff for vector-based item matching.</p>
          </div>

          <Button type="submit">
            <Save className="h-4 w-4 mr-2" /> Save System Settings
          </Button>
        </form>
      </Card>
    </DashboardShell>
  );
}
