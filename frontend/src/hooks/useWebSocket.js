import { useEffect, useState } from 'react';
import socket from '../services/socket';

const useWebSocket = (eventName) => {
  const [data, setData] = useState(null);

  useEffect(() => {
    const handleEvent = (eventData) => {
      setData(eventData);
    };

    socket.on(eventName, handleEvent);
    return () => {
      socket.off(eventName, handleEvent);
    };
  }, [eventName]);

  const emit = (event, payload) => {
    socket.emit(event, payload);
  };

  return { data, emit };
};

export default useWebSocket;