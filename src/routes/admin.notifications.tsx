import { createFileRoute } from "@tanstack/react-router";
import { DashboardShell } from "@/components/portal/DashboardShell";
import { PageHeader, StatCard } from "@/components/shared/ui";
import { Card } from "@/components/ui/card";
import { Bell, Mail, MessageSquare, CheckCircle2 } from "lucide-react";

export const Route = createFileRoute("/admin/notifications")({
  head: () => ({ meta: [{ title: "Notifications — Admin Portal" }] }),
  component: AdminNotifications,
});

function AdminNotifications() {
  return (
    <DashboardShell role="admin">
      <PageHeader
        title="Notification Delivery Monitoring"
        subtitle="Track automated emails, in-app notifications, and dispatch logs."
      />

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <StatCard label="Emails Dispatched" value="1,420" icon={Mail} tone="primary" />
        <StatCard label="In-App Alerts" value="3,890" icon={Bell} tone="secondary" />
        <StatCard label="Delivery Rate" value="99.4%" icon={CheckCircle2} tone="success" />
        <StatCard label="SMTP Status" value="Development Log" icon={MessageSquare} tone="accent" />
      </div>

      <Card className="mt-6 p-6">
        <h3 className="text-lg font-bold text-foreground mb-4">Recent Notification Dispatch Log</h3>
        <div className="space-y-3 text-sm">
          {[
            { id: 1, type: "EMAIL", recipient: "n210495@rguktn.ac.in", subject: "Compatible Donation Available", status: "LOGGED", time: "Just now" },
            { id: 2, type: "EMAIL", recipient: "lasyapriyaneelisetty0310@gmail.com", subject: "New compatible NGO match found", status: "LOGGED", time: "2 mins ago" },
            { id: 3, type: "IN_APP", recipient: "Aarav Sharma", subject: "Donation Delivered to Hope Foundation", status: "DELIVERED", time: "1 hour ago" },
          ].map((n) => (
            <div key={n.id} className="flex items-center justify-between p-3 border border-border rounded-lg">
              <div>
                <p className="font-semibold text-foreground">{n.subject}</p>
                <p className="text-xs text-muted-foreground">{n.type} · To: {n.recipient}</p>
              </div>
              <div className="text-right">
                <span className="rounded-full bg-emerald-100 text-emerald-800 dark:bg-emerald-900/40 dark:text-emerald-300 px-2.5 py-0.5 text-xs font-bold">
                  {n.status}
                </span>
                <p className="text-[11px] text-muted-foreground mt-1">{n.time}</p>
              </div>
            </div>
          ))}
        </div>
      </Card>
    </DashboardShell>
  );
}
