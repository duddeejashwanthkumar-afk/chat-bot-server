import React, { useState } from "react";
import { sendQuestion, downloadPDF } from "./api";
import ReactMarkdown from "react-markdown";
import "./chat.css";

function Chat() {

  const [messages,setMessages]=useState([]);
  const [input,setInput]=useState("");
  const [sop,setSop]=useState("");

  const sendMessage=async()=>{

    if(!input) return;

    const userMsg={role:"user",text:input};

    setMessages(prev=>[...prev,userMsg]);

    const res=await sendQuestion(input);

    const botMsg={
      role:"bot",
      text:res.data.response,
      type:res.data.type
    };

    setMessages(prev=>[...prev,botMsg]);

    if(res.data.type==="sop"){
      setSop(res.data.response);
    }

    setInput("");
  };

  const handleKey=(e)=>{
    if(e.key==="Enter"){
      sendMessage();
    }
  };

  const downloadSOP=async()=>{

    const res=await downloadPDF(sop);

    const url=window.URL.createObjectURL(new Blob([res.data]));

    const link=document.createElement("a");

    link.href=url;
    link.download="sop.pdf";

    link.click();
  };

  return(

  <div className="chatContainer">

    <h1>SOP AI Assistant</h1>

    <div className="chatBox">

      {messages.map((msg,i)=>(
        <div key={i} className={msg.role==="user"?"userMsg":"botMsg"}>
          <ReactMarkdown>{msg.text}</ReactMarkdown>
        </div>
      ))}

    </div>

    <input
      value={input}
      onChange={(e)=>setInput(e.target.value)}
      onKeyDown={handleKey}
      placeholder="Ask question or generate SOP..."
      className="chatInput"
    />

    <button onClick={sendMessage}>Send</button>

    {sop && (
      <button onClick={downloadSOP}>
        Download SOP PDF
      </button>
    )}

  </div>

  );
}

export default Chat;