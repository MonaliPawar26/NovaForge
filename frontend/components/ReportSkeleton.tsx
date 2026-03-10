"use client";

import { motion } from "framer-motion";

export function ReportSkeleton() {
  return (
    <div className="space-y-6 animate-pulse">
      {[1, 2, 3].map((i) => (
        <motion.div
          key={i}
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: i * 0.1 }}
        >
          <div className="h-6 w-48 bg-dark-600 rounded-lg mb-3" />
          <div className="space-y-2">
            <div className="h-4 w-full bg-dark-600 rounded" />
            <div className="h-4 w-5/6 bg-dark-600 rounded" />
            <div className="h-4 w-4/5 bg-dark-600 rounded" />
          </div>
        </motion.div>
      ))}
    </div>
  );
}
