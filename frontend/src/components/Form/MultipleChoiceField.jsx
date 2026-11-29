import "./Question";

const placeholderOption = "Select";

export default function MultipleChoiceField({ choices, onChange }) {

  choices.unshift(placeholderOption)

  const options = choices.map((choice, index) => {
    if (choice == "Select") {
      return <option key={index} value={null}>{choice}</option>;
    };

    return <option key={index} value={choice.toLowerCase()}>{choice}</option>;
  });

  return (
    <select className="h-12 rounded-r-xl outline outline-black bg-blue-800" onChange={onChange}>{options}</select>
  );
}
