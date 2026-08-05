import { createFileRoute } from "@tanstack/react-router";
import { DashboardShell } from "@/components/portal/DashboardShell";
import { PageHeader } from "@/components/shared/ui";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Download, FileText, BarChart } from "lucide-react";
import { toast } from "sonner";

export const Route = createFileRoute("/admin/reports")({
  head: () => ({ meta: [{ title: "Reports & Export — Admin Portal" }] }),
  component: AdminReports,
});

function AdminReports() {
  const downloadCSV = (title: string) => {
    toast.success(`Exporting ${title} report to CSV...`);
  };

  return (
    <DashboardShell role="admin">
      <PageHeader
        title="Reports & Analytics Export"
        subtitle="Generate and download system compliance and donation audit summaries."
      />

      <div className="grid gap-6 md:grid-cols-2">
        <Card className="p-6">
          <div className="flex items-center gap-3 mb-3">
            <FileText className="h-6 w-6 text-indigo-600 dark:text-indigo-400" />
            <h3 className="text-lg font-bold text-foreground">Donation Lifecycle Audit Summary</h3>
          </div>
          <p className="text-sm text-muted-foreground mb-4">
            Complete audit trail of all donations, timestamps, donor details, NGO matches, and delivery acknowledgments.
          </p>
          <Button onClick={() => downloadCSV("Donation Lifecycle")}>
            <Download className="h-4 w-4 mr-2" /> Download CSV Report
          </Button>
        </Card>

        <Card className="p-6">
          <div className="flex items-center gap-3 mb-3">
            <BarChart className="h-6 w-6 text-indigo-600 dark:text-indigo-400" />
            <h3 className="text-lg font-bold text-foreground">NGO Demand Fulfillment Metrics</h3>
          </div>
          <p className="text-sm text-muted-foreground mb-4">
            Detailed report on NGO demand quantities requested, quantities fulfilled, and matching response times.
          </p>
          <Button variant="outline" onClick={() => downloadCSV("NGO Demand Metrics")}>
            <Download className="h-4 w-4 mr-2" /> Download CSV Summary
          </Button>
        </Card>
      </div>
    </DashboardShell>
  );
}
