import Banner from './components/Banner.jsx';
import { Route, Routes } from 'react-router';

import Form from './pages/Form.jsx';
import Play from './pages/Play.jsx';

export default function App() {
  return (
    <div>
      <Banner/>

      <main className='mx-auto max-w-4xl p-6'>
        <Routes>
          
          <Route path = "/form" element = {<Form/>} />
          <Route path = "/" element = {<Form/>} />

          <Route path = "/play" element = {<Play/>} />
          <Route path = "*" element = {<p> Page not found </p>} />

        </Routes>
      </main>

    </div>
  )
}