import { useState } from "react";
import axios from "axios";

function AddBook() {
    const [formData, setFormData] = useState({
        title: "",
        author: "",
        price: "",
    })


    const handleChange = (e) => {
        setFormData({ ...formData, [e.target.name]: e.target.value })
        console.log(formData)
    }

    const handleSubmit = async (e) => {

        e.preventDefault();
        try {
            const response = await axios.post("http://127.0.0.1:8000/api/list-create-book/")
            console.log(response)
            alert("New book added.")
            console.log(formData)
        } catch (error) {
            console.error("Error adding book");
        }

    }
    return(
        <section>
            <h1>Add Book</h1>
            <form onSubmit={handleSubmit}>
                <div>
                    <label htmlFor="title">Book Title</label>
                    <input type="text" name="title" value={formData.title} onChange={handleChange} />
                </div>

                <div>
                    <label htmlFor="author">Author</label>
                    <input type="text" name="author" value={formData.author} onChange={handleChange}/>
                </div>
                
                <div>
                    <label htmlFor="price">Price</label>
                    <input type="text" name="price" value={formData.price} onChange={handleChange}/>
                </div>



                <div>
                    <button type="submit">Add Book</button>
                </div>
            </form>
        </section>
    )
}

export default AddBook