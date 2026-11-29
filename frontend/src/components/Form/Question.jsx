export default function Container({ prompt }) {
  return (
    <div className="flex items-center outline outline-black bg-blue-700 rounded-l-xl h-12 w-58">
      <label className="ml-1">{prompt}</label>
    </div>
  );
}
