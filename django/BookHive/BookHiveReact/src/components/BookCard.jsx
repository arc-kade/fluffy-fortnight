import {Link} from "react-router-dom"
import { useContext } from "react"

import {ThemeContext} from "./ThemeContext"

function BookCard(props){
    const{theme,setTheme}=useContext(ThemeContext)
    return(
        <div className={`card ${theme}`}>
            <h3>{props.book_name}</h3>
            <p>Rs {props.price}</p>
            <p>{props.author}</p>
            <Link to={`/book/${props.id}`}>View Detail</Link>
        </div>
    )
}

export default BookCard