import { useState, type Dispatch, type SetStateAction } from "react";
import { Chatbot } from "supersimpledev";
import dayjs from "dayjs";
import "./ChatInput.css";

type ChatInputProps = {
  chatMessages: {
    id: string,
    message: string,
    sender: "user" | "robot",
    timestamp: number
  }[],
  setChatMessages: Dispatch<SetStateAction<ChatInputProps["chatMessages"]>>;
};

export function ChatInput({ chatMessages, setChatMessages }: ChatInputProps) {
  const [inputText, setInputText] = useState("");
  const [isLoading, setIsLoading] = useState(true);
  
  function saveInputText(event: React.ChangeEvent<HTMLInputElement>): void {
    setInputText(event.target.value);
    return;
  }

  async function sendMessage(): Promise<void> {
    const prevInputText: string = inputText;
    if (prevInputText.replace(/\s/g, "") == "") {
      console.log("The input is empty");
      return;
    }
    setInputText("");
    const latestId = crypto.randomUUID();
    const timestamp = dayjs().valueOf();

    // Add user message and loading message
    setChatMessages((currentMessages) => [
      ...currentMessages,
      {
        message: prevInputText,
        sender: "user",
        id: crypto.randomUUID(),
        timestamp: timestamp
      },
      {
        message: "Loading...",
        sender: "robot",
        id: latestId,
        timestamp: timestamp
      }
    ]);

    const response = await Chatbot.getResponseAsync(prevInputText);
    setIsLoading(false);
    // Update loading message with actual response using functional update to get latest state
    setChatMessages((currentMessages) =>
      currentMessages.map((chatMessage) =>
        chatMessage.id === latestId
          ? { ...chatMessage, message: response }
          : chatMessage
      )
    );
    return;
  }

  function clearMessages() {
    localStorage.setItem('messages', JSON.stringify([]));
    setChatMessages([]);
    return;
  }

  return (
    <div className="chat-input-container">
      <input
        placeholder="Send a message to Chatbot..."
        size={30}
        value={inputText}
        onChange={saveInputText}
        onKeyDown={(e) => {
          if (e.key === "Enter") {
            sendMessage();
          } else if (e.key === "Escape") {
            setInputText("");
          }
        }}
        className="chat-input"
      />
      <button
        onClick={sendMessage}
        className="green-button"
      >
        Send
      </button>
      <button
        onClick={clearMessages}
        className="gray-button"
      >
        Clear
      </button>
    </div>
  );
}