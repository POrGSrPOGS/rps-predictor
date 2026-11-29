export default function TextField({ exampleInput, min, max, onChange }) {
  return (
    <div className = "flex items-center outline outline-black bg-blue-800 rounded-r-xl">
      <input
        className="ml-1 outline-0 h-full w-full"
        type="number"
        min={min}
        max={max}
        placeholder={`e.g ${exampleInput}`}
        onChange = {onChange}
      />
    </div>

  );
}
