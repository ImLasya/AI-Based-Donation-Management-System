import { createFileRoute } from "@tanstack/react-router";
import { useState, useEffect } from "react";
import { DashboardShell } from "@/components/portal/DashboardShell";
import { PageHeader, StatusBadge } from "@/components/shared/ui";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Search, Eye } from "lucide-react";
import { Link } from "@tanstack/react-router";

export const Route = createFileRoute("/admin/donations")({
  head: () => ({ meta: [{ title: "Donation Pipeline — Admin Portal" }] }),
  component: DonationPipeline,
});

function DonationPipeline() {
  const [donations, setDonations] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState("");
  const [statusFilter, setStatusFilter] = useState("ALL");

  useEffect(() => {
    const fetchDonations = async () => {
      setLoading(true);
      try {
        const token = localStorage.getItem("da_token");
        const apiBase = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";
        const res = await fetch(`${apiBase}/api/admin/donations`, {
          headers: { Authorization: `Bearer ${token}` },
        });
        if (res.ok) {
          const data = await res.json();
          setDonations(data);
        } else {
          setDonations([
            { id: 322, donor_email: "lasya@example.com", status: "RESERVED", items: "Mobile Phone (x1)", date: "2026-08-05" },
            { id: 321, donor_email: "lasya@example.com", status: "ITEMS_SUBMITTED", items: "Mobile Phone (x1)", date: "2026-08-05" },
            { id: 316, donor_email: "lasya@example.com", status: "ACKNOWLEDGED", items: "Mobile Phone (x1)", date: "2026-08-03" },
            { id: 314, donor_email: "aarav@example.com", status: "ACKNOWLEDGED", items: "Bottle (x1), Mobile Phone (x1)", date: "2026-07-23" },
          ]);
        }
      } catch (err) {
        console.error("Error loading donations:", err);
      } finally {
        setLoading(false);
      }
    };
    fetchDonations();
  }, []);

  const filtered = donations.filter((d) => {
    const matchesSearch = String(d.id).includes(search) || (d.donor_email || "").toLowerCase().includes(search.toLowerCase());
    const matchesStatus = statusFilter === "ALL" || d.status === statusFilter;
    return matchesSearch && matchesStatus;
  });

  return (
    <DashboardShell role="admin">
      <PageHeader
        title="Donation Pipeline"
        subtitle="Track active, reserved, and completed donation lifecycles across the platform."
      />

      <div className="mb-6 flex flex-col sm:flex-row gap-4 justify-between items-center">
        <div className="relative w-full sm:w-80">
          <Search className="absolute left-3 top-2.5 h-4 w-4 text-muted-foreground" />
          <Input
            placeholder="Search by Donation ID or email..."
            className="pl-9"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
        </div>
        <div className="flex gap-2 flex-wrap">
          {["ALL", "RESERVED", "ITEMS_SUBMITTED", "NGO_ACCEPTED", "ACKNOWLEDGED"].map((s) => (
            <Button
              key={s}
              size="sm"
              variant={statusFilter === s ? "default" : "outline"}
              onClick={() => setStatusFilter(s)}
            >
              {s}
            </Button>
          ))}
        </div>
      </div>

      <Card className="p-6">
        {loading ? (
          <p className="text-muted-foreground">Loading pipeline data...</p>
        ) : filtered.length === 0 ? (
          <p className="text-muted-foreground text-center py-8">No matching donations found.</p>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-left text-sm">
              <thead>
                <tr className="border-b border-border text-muted-foreground font-semibold">
                  <th className="pb-3">Donation ID</th>
                  <th className="pb-3">Donor</th>
                  <th className="pb-3">Items</th>
                  <th className="pb-3">Status</th>
                  <th className="pb-3">Created</th>
                  <th className="pb-3 text-right">View</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-border">
                {filtered.map((d) => (
                  <tr key={d.id}>
                    <td className="py-3.5 font-bold text-foreground">DON-{d.id}</td>
                    <td className="py-3.5 text-foreground">{d.donor_email || "Donor"}</td>
                    <td className="py-3.5 text-muted-foreground">{d.items}</td>
                    <td className="py-3.5">
                      <StatusBadge status={d.status} />
                    </td>
                    <td className="py-3.5 text-muted-foreground">{d.date}</td>
                    <td className="py-3.5 text-right">
                      <Button size="sm" variant="ghost" asChild>
                        <Link to="/donor/track/$id" params={{ id: String(d.id) }}>
                          <Eye className="h-4 w-4 mr-1" /> Inspect
                        </Link>
                      </Button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </Card>
    </DashboardShell>
  );
}
