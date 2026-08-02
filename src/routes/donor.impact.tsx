import { createFileRoute, Navigate } from "@tanstack/react-router";

export const Route = createFileRoute("/donor/impact")({
  component: () => <Navigate to="/donor/dashboard" replace />,
});
