import dayjs from 'dayjs';
import RobotProfileImage from "../assets/robot.png";
import UserProfileImage from "../assets/user.png";
import LoadingSpinnerImage from "../assets/loading-spinner.gif";
import "./ChatMessage.css";

type ChatMessageProps = {
  message: string;
  sender: "user" | "robot";
  timestamp: number;
};

export function ChatMessage({ message, sender, timestamp }: ChatMessageProps) {

  return (
    <div className={(sender === "robot" ? "chat-message-robot" : "chat-message-user")}>
      {sender === "robot" && (
        <img src={RobotProfileImage} className="chat-message-profile" />
      )}
      <div className="chat-message-text">
        {
          (message === "Loading..." && sender === "robot") ?
            (
              <img className="spinner" src={LoadingSpinnerImage} />
            )
            :
            (message)
        }
        <div className="timestamp">
          {dayjs(timestamp).format("HH:mm")}
        </div>
      </div>
      {sender === "user" && (
        <img src={UserProfileImage} className="chat-message-profile" />
      )}
    </div>
  );
}
