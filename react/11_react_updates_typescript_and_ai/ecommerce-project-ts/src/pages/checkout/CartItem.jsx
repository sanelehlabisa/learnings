import axios from "axios";
import { formartMoney } from "../../utils/money";
import { useState } from "react";

export function CartItem({ cartItem, loadCart }) {
    const deleteCartItem = async () => {
        await axios.delete(`/api/cart-items/${cartItem.productId}`);
        await loadCart();
    }

    const [showTextbox, setShowTextbox] = useState(false);
    const [quantity, setQuantity] = useState(cartItem.quantity);
    async function haddleUpdateQuantity() {
        await axios.put(`/api/cart-items/${cartItem.productId}`, {
            quantity: Number(quantity)
        });
        await loadCart();
    }
    return (
        <>
            <img 
                className="product-image"
                src={cartItem.product.image} 
                data-testid="product-image" 
            />

            <div className="cart-item-details">
                <div 
                    className="product-name"
                    data-testid="product-name"
                >
                    {cartItem.product.name}
                </div>
                <div 
                    className="product-price"
                    data-testid="product-price"
                >
                    {formartMoney(cartItem.product.priceCents)}
                </div>
                <div 
                    className="product-quantity" 
                    data-testid="product-quantity"
                >
                    <span>
                        Quantity: {
                            showTextbox ? (
                                <input 
                                    className="textbox" 
                                    style={
                                        {width: `${50}px`}
                                    } 
                                    type="text" 
                                    value={quantity} 
                                    onChange={
                                        (event) => {
                                            setQuantity(Number(event.target.value));
                                        }
                                    }
                                    onKeyDown={
                                        async (event) => {
                                            switch(event.key) {
                                                case "Enter":
                                                await haddleUpdateQuantity();
                                                break;
                                                case "Escape":
                                                setQuantity(cartItem.quantity);
                                                setShowTextbox(false);
                                                break;
                                            }
                                        }
                                    }
                                />
                            ) : (
                                <span 
                                    className="quantity-label"
                                >
                                    {cartItem.quantity}
                                </span>
                            )
                        }
                    </span>
                    <span 
                        className="update-quantity-link link-primary"
                        onClick={
                            async () => {
                                if(showTextbox) {
                                    await haddleUpdateQuantity();
                                }
                                setShowTextbox(!showTextbox)
                            }
                        }
                        data-testid="update-quantity-link"
                    >
                        Update
                    </span>
                    <span 
                        className="delete-quantity-link link-primary"
                        onClick={deleteCartItem}
                        data-testid="delete-quantity-link"
                    >
                        Delete
                    </span>
                </div>
            </div>
        </>
    );
}