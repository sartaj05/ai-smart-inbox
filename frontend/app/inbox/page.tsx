"use client";

import { useEffect, useState } from "react";

type Message = {
  id: string;
  platform: "whatsapp" | "instagram" | "telegram";
  sender_name: string;
  content: string;
  priority: "critical" | "high" | "normal" | "low" | "promotional";
  priority_score: number;
  is_vip: boolean;
  created_at: string;
};

type MessageResponse = {
  items: Message[];
  total: number;
};

const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export default function InboxPage() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const controller = new AbortController();

    async function loadMessages() {
      try {
        const response = await fetch(`${API_URL}/api/v1/inbox/messages`, {
          signal: controller.signal,
        });
        if (!response.ok) {
          throw new Error("The inbox API returned an error.");
        }
        const data = (await response.json()) as MessageResponse;
        setMessages(data.items);
      } catch (requestError) {
        if (requestError instanceof DOMException && requestError.name === "AbortError") {
          return;
        }
        setError("Unable to load the inbox. Start the FastAPI backend and try again.");
      } finally {
        setIsLoading(false);
      }
    }

    loadMessages();
    return () => controller.abort();
  }, []);

  return (
    <main className="inbox-shell">
      <header className="inbox-header">
        <div>
          <p className="eyebrow">Unified inbox</p>
          <h1>What needs your attention?</h1>
        </div>
        <span className="inbox-count">{messages.length} messages</span>
      </header>

      {isLoading && <p className="empty-state">Loading messages...</p>}
      {error && <p className="error-state">{error}</p>}
      {!isLoading && !error && messages.length === 0 && (
        <p className="empty-state">Your inbox is clear.</p>
      )}

      <section className="message-list" aria-label="Inbox messages">
        {messages.map((message) => (
          <article className="message-card" key={message.id}>
            <div className="message-card-header">
              <div>
                <p className="message-sender">{message.sender_name}</p>
                <p className="message-platform">{message.platform}</p>
              </div>
              <span className={`priority-badge priority-${message.priority}`}>
                {message.priority} / {message.priority_score}
              </span>
            </div>
            <p className="message-content">{message.content}</p>
            {message.is_vip && <span className="vip-label">VIP contact</span>}
          </article>
        ))}
      </section>
    </main>
  );
}
