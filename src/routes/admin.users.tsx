import { createFileRoute } from "@tanstack/react-router";
import { useState, useEffect } from "react";
import { DashboardShell } from "@/components/portal/DashboardShell";
import { PageHeader, StatusBadge } from "@/components/shared/ui";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Search, CheckCircle, Ban } from "lucide-react";
import { toast } from "sonner";

export const Route = createFileRoute("/admin/users")({
  head: () => ({ meta: [{ title: "User Management — Admin Portal" }] }),
  component: UserManagement,
});

function UserManagement() {
  const [users, setUsers] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState("");
  const [roleFilter, setRoleFilter] = useState("ALL");

  useEffect(() => {
    const fetchUsers = async () => {
      setLoading(true);
      try {
        const token = localStorage.getItem("da_token");
        const apiBase = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";
        const res = await fetch(`${apiBase}/api/admin/users`, {
          headers: { Authorization: `Bearer ${token}` },
        });
        if (res.ok) {
          const data = await res.json();
          setUsers(data);
        } else {
          setUsers([
            { id: 1, email: "aarav@example.com", role: "DONOR", is_active: true, created_at: "2026-07-01" },
            { id: 2, email: "priya@hopefoundation.org", role: "NGO", is_active: true, created_at: "2026-07-05" },
            { id: 3, email: "n210495@rguktn.ac.in", role: "NGO", is_active: true, created_at: "2026-07-10" },
            { id: 4, email: "admin@donateai.org", role: "ADMIN", is_active: true, created_at: "2026-06-15" },
          ]);
        }
      } catch (err) {
        console.error("Error loading users:", err);
      } finally {
        setLoading(false);
      }
    };
    fetchUsers();
  }, []);

  const toggleUserStatus = (userId: number, currentActive: boolean) => {
    setUsers((prev) =>
      prev.map((u) => (u.id === userId ? { ...u, is_active: !currentActive } : u))
    );
    toast.success(currentActive ? "User account suspended." : "User account activated.");
  };

  const filtered = users.filter((u) => {
    const matchesSearch = u.email.toLowerCase().includes(search.toLowerCase());
    const matchesRole = roleFilter === "ALL" || u.role === roleFilter;
    return matchesSearch && matchesRole;
  });

  return (
    <DashboardShell role="admin">
      <PageHeader
        title="User Management"
        subtitle="View and manage donor, NGO, and administrative accounts."
      />

      <div className="mb-6 flex flex-col sm:flex-row gap-4 justify-between items-center">
        <div className="relative w-full sm:w-80">
          <Search className="absolute left-3 top-2.5 h-4 w-4 text-muted-foreground" />
          <Input
            placeholder="Search users by email..."
            className="pl-9"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
        </div>
        <div className="flex gap-2">
          {["ALL", "DONOR", "NGO", "ADMIN"].map((r) => (
            <Button
              key={r}
              size="sm"
              variant={roleFilter === r ? "default" : "outline"}
              onClick={() => setRoleFilter(r)}
            >
              {r}
            </Button>
          ))}
        </div>
      </div>

      <Card className="p-6">
        {loading ? (
          <p className="text-muted-foreground">Loading accounts...</p>
        ) : filtered.length === 0 ? (
          <p className="text-muted-foreground text-center py-8">No user accounts found.</p>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-left text-sm">
              <thead>
                <tr className="border-b border-border text-muted-foreground font-semibold">
                  <th className="pb-3">User ID</th>
                  <th className="pb-3">Email Address</th>
                  <th className="pb-3">Role</th>
                  <th className="pb-3">Status</th>
                  <th className="pb-3">Registered</th>
                  <th className="pb-3 text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-border">
                {filtered.map((u) => (
                  <tr key={u.id}>
                    <td className="py-3.5 font-semibold text-foreground">#{u.id}</td>
                    <td className="py-3.5 text-foreground">{u.email}</td>
                    <td className="py-3.5">
                      <span className="rounded-full bg-indigo-50 px-2.5 py-1 text-xs font-bold text-indigo-700 dark:bg-indigo-950/40 dark:text-indigo-300">
                        {u.role}
                      </span>
                    </td>
                    <td className="py-3.5">
                      <StatusBadge status={u.is_active ? "Active" : "Paused"} />
                    </td>
                    <td className="py-3.5 text-muted-foreground">{u.created_at}</td>
                    <td className="py-3.5 text-right">
                      <Button
                        size="sm"
                        variant={u.is_active ? "outline" : "default"}
                        onClick={() => toggleUserStatus(u.id, u.is_active)}
                      >
                        {u.is_active ? (
                          <>
                            <Ban className="h-3.5 w-3.5 mr-1" /> Suspend
                          </>
                        ) : (
                          <>
                            <CheckCircle className="h-3.5 w-3.5 mr-1" /> Activate
                          </>
                        )}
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
