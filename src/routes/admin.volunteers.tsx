import { createFileRoute } from "@tanstack/react-router";
import { DashboardShell } from "@/components/portal/DashboardShell";
import { PageHeader, StatCard } from "@/components/shared/ui";
import { Card } from "@/components/ui/card";
import { HeartHandshake, Phone, Mail, CheckCircle } from "lucide-react";

export const Route = createFileRoute("/admin/volunteers")({
  head: () => ({ meta: [{ title: "Volunteer Management — Admin Portal" }] }),
  component: AdminVolunteers,
});

function AdminVolunteers() {
  return (
    <DashboardShell role="admin">
      <PageHeader
        title="Volunteer Management"
        subtitle="Manage field logistics coordinators and pickup volunteers."
      />

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <StatCard label="Active Volunteers" value="48" icon={HeartHandshake} tone="primary" />
        <StatCard label="Pickups Completed" value="1,240" icon={CheckCircle} tone="success" />
        <StatCard label="Avg Response Time" value="18 mins" icon={HeartHandshake} tone="accent" />
        <StatCard label="Rating" value="4.9 / 5.0" icon={CheckCircle} tone="secondary" />
      </div>

      <Card className="mt-6 p-6">
        <h3 className="text-lg font-bold text-foreground mb-4">Assigned Field Coordinators</h3>
        <div className="space-y-3 text-sm">
          {[
            { id: 1, name: "Ramesh Kumar", phone: "+91 98765 43210", email: "ramesh@volunteer.org", assigned: 14 },
            { id: 2, name: "Suresh Verma", phone: "+91 91234 56789", email: "suresh@volunteer.org", assigned: 9 },
            { id: 3, name: "Anita Sharma", phone: "+91 99887 76655", email: "anita@volunteer.org", assigned: 21 },
          ].map((v) => (
            <div key={v.id} className="flex items-center justify-between p-3.5 border border-border rounded-lg">
              <div>
                <p className="font-bold text-foreground">{v.name}</p>
                <div className="flex gap-4 text-xs text-muted-foreground mt-1">
                  <span className="flex items-center gap-1"><Phone className="h-3 w-3" /> {v.phone}</span>
                  <span className="flex items-center gap-1"><Mail className="h-3 w-3" /> {v.email}</span>
                </div>
              </div>
              <div className="text-right">
                <span className="rounded-full bg-emerald-100 text-emerald-800 dark:bg-emerald-900/40 dark:text-emerald-300 px-2.5 py-0.5 text-xs font-bold">
                  {v.assigned} Pickups Managed
                </span>
              </div>
            </div>
          ))}
        </div>
      </Card>
    </DashboardShell>
  );
}
