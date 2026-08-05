import { createFileRoute } from "@tanstack/react-router";
import { DashboardShell } from "@/components/portal/DashboardShell";
import { PageHeader, StatCard } from "@/components/shared/ui";
import { Card } from "@/components/ui/card";
import { BarChart3, ClipboardList, CheckCircle, Clock } from "lucide-react";

export const Route = createFileRoute("/admin/demands")({
  head: () => ({ meta: [{ title: "Demand Analytics — Admin Portal" }] }),
  component: AdminDemands,
});

function AdminDemands() {
  return (
    <DashboardShell role="admin">
      <PageHeader
        title="Demand Analytics & Registries"
        subtitle="Overview of platform NGO demands, urgency levels, and fulfillment rates."
      />

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <StatCard label="Total Demands" value="142" icon={ClipboardList} tone="primary" />
        <StatCard label="Open / Active" value="29" icon={Clock} tone="secondary" />
        <StatCard label="Fulfilled Demands" value="113" icon={CheckCircle} tone="success" />
        <StatCard label="Fulfillment Rate" value="79.5%" icon={BarChart3} tone="accent" />
      </div>

      <Card className="mt-6 p-6">
        <h3 className="text-lg font-bold text-foreground mb-4">Urgent Demands Currently Active</h3>
        <div className="space-y-3 text-sm">
          {[
            { id: 40, ngo: "Hope Foundation", title: "Mobile Phones Needed", priority: "HIGH", needed: 1, fulfilled: 0 },
            { id: 115, ngo: "Helping Hands", title: "Mobile Phones Needed", priority: "HIGH", needed: 1, fulfilled: 0 },
            { id: 114, ngo: "Hope Foundation", title: "Needed Books", priority: "MEDIUM", needed: 8, fulfilled: 0 },
          ].map((d) => (
            <div key={d.id} className="flex items-center justify-between p-3.5 border border-border rounded-lg">
              <div>
                <p className="font-bold text-foreground">#{d.id} · {d.title}</p>
                <p className="text-xs text-muted-foreground">NGO: {d.ngo}</p>
              </div>
              <div className="text-right">
                <span className="rounded-full bg-indigo-100 text-indigo-800 dark:bg-indigo-900/40 dark:text-indigo-300 px-2.5 py-0.5 text-xs font-bold">
                  {d.priority} PRIORITY
                </span>
                <p className="text-xs font-semibold text-foreground mt-1">Needed: {d.needed} · Fulfilled: {d.fulfilled}</p>
              </div>
            </div>
          ))}
        </div>
      </Card>
    </DashboardShell>
  );
}
