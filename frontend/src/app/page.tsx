"use client";
import Register from "@/pages/register1";
import { useEffect, useState } from "react";

export default function Home() {
  return (
    <div className="flex flex-col items-center justify-center min-h-screen py-2">
      <div className="flex items-center justify-center h-64 rounded-lg">
        <h1 className="text-2xl font-bold italic">Hello, Welcome to the Next-FastAPI App</h1>
      </div>
        <p className="text-lg mt-4">Please register to continue.</p>
      <div>
        <Register />
      </div>
    </div>
  )
}