"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";

/** Redirect /pipeline to /idea where the live pipeline runs. */
export default function PipelinePage() {
  const router = useRouter();
  useEffect(() => {
    router.replace("/idea");
  }, [router]);
  return (
    <div className="min-h-screen bg-dark-900 flex items-center justify-center">
      <p className="text-slate-400">Redirecting...</p>
    </div>
  );
}
