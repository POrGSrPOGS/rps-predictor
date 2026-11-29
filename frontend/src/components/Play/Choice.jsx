export default function Choice({ text, onClick }) {
  return (
    <button 
        className="flex items-center justify-center bg-blue-500 rounded-sm w-20 h-10 m-1"
        onClick={onClick}
    >
      <label className = "font-bold">
        {text}
        </label>
    </button>
  );
}
