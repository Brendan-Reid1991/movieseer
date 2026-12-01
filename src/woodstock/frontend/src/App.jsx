import { ChakraProvider } from '@chakra-ui/react'
import { defaultSystem } from "@chakra-ui/react"
import Header from "./components/Header";
import { Button } from '@chakra-ui/react';

function App() {

  return (
    <ChakraProvider value={defaultSystem}>
      <Header />
    </ChakraProvider>
  )
}

export default App;