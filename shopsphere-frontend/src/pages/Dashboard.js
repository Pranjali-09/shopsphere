import React, { useEffect, useState } from "react";
import API from "../api/api";

function Dashboard() {
    const [products, setProducts] = useState([]);

    useEffect(() => {
        const fetchProducts = async () => {
            const res = await API.get("/products/");
            setProducts(res.data);
        };

        fetchProducts();
    }, []);

    return (
        <div>
            <h2>Products</h2>
            {JSON.stringify(products)}
        </div>
    );
}

export default Dashboard;