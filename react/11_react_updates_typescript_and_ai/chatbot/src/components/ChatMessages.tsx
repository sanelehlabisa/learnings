import { useEffect, useRef } from "react";
import { ChatMessage } from "./ChatMessage";
import "./ChatMessages.css";

type ChatMessagesProps = {
  chatMessages: {
    id: string,
    message: string,
    sender: "user" | "robot",
    timestamp: number
  }[]
};

export function ChatMessages({ chatMessages } : ChatMessagesProps) {
  function useAutoScroll(dependencies: ChatMessagesProps["chatMessages"][]) {
    const chatMessagesRef = useRef<HTMLDivElement | null>(null);
    useEffect(
      () => {
        const containerElem: HTMLDivElement | null = chatMessagesRef.current;
        if (containerElem) {
          containerElem.scrollTop = containerElem.scrollHeight;
        }
      },
      [dependencies]
    );

    return chatMessagesRef;
  }
  const chatMessagesRef = useAutoScroll([chatMessages])

  return (
    <div className="chat-messages-container" ref={chatMessagesRef}>
      {
        (chatMessages.length === 0) ? (
          <p>Welcome to the chatbot project! Send a message using the textbox below.</p>
        ) : (
          chatMessages.map((chatMessage) => {
            return (
              <ChatMessage
                message={chatMessage.message}
                sender={chatMessage.sender}
                key={chatMessage.id}
                timestamp={chatMessage.timestamp}
              />
            );
          })
        )
      }
    </div>
  );
}