"use client";

import { motion } from "framer-motion";

export function PipelineSkeleton() {
  return (
    <div className="space-y-3">
      {[1, 2, 3, 4, 5, 6, 7].map((i) => (
        <motion.div
          key={i}
          initial={{ opacity: 0 }}
          animate={{ opacity: 0.6 }}
          transition={{ delay: i * 0.05 }}
          className="flex items-center gap-4 p-4 rounded-xl bg-dark-800/50 border border-dark-600"
        >
          <div className="w-12 h-12 rounded-full bg-dark-600 animate-pulse" />
          <div className="flex-1 space-y-2">
            <div className="h-4 w-32 bg-dark-600 rounded animate-pulse" />
            <div className="h-3 w-48 bg-dark-600 rounded animate-pulse" />
          </div>
        </motion.div>
      ))}
    </div>
  );
}
