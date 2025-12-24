import { NavLink, useNavigate, useSearchParams } from "react-router";
import SearchIcon from "../assets/images/icons/search-icon.png";
import CartIcon from "../assets/images/icons/cart-icon.png";
import LogoWhite from "../assets/images/logo-white.png";
import MobileLogoWhite from "../assets/images/mobile-logo-white.png";
import "./Header.css";
import { useState } from "react";

type HeaderProps = {
    cart: {
        productId: string,
        quantity: number,
        deliveryOptionId: string,
    }[]
};

export function Header({ cart }: HeaderProps) {
    let totalQuantity = 0;
    cart.forEach(
        (cartItem) => {
            totalQuantity += cartItem.quantity;
        }
    );
    const navigate = useNavigate();

    const [searchParams] = useSearchParams();
    const search = searchParams.get("search");
    const [searchText, setSearchText] = useState(search ? search : "");
    return (
        <>
            <div className="header">
                <div className="left-section">
                    <NavLink 
                    to="/" 
                    className="header-link"
                    data-testid="header-link"    
                >
                        <img 
                            className="logo"
                            src={LogoWhite} 
                            data-testid="logo-image"
                        />
                        <img 
                            className="mobile-logo"
                            src={MobileLogoWhite} 
                            data-testid="mobile-logo-image"
                        />
                    </NavLink>
                </div>

                <div className="middle-section">
                    <input 
                        className="search-bar" 
                        type="text" 
                        placeholder="Search"
                        onChange={
                            (event) => {
                                setSearchText(event.target.value);
                            }
                        } 
                        value={searchText}
                        data-testid="search-bar"
                    />

                    <button 
                        className="search-button"
                        onClick={
                            () => {
                                navigate(`/?search=${searchText}`);
                            }
                        }
                        data-testid="search-button"
                    >
                        <img 
                            className="search-icon" 
                            src={SearchIcon} 
                            data-testid="search-icon"
                        />
                    </button>
                </div>

                <div className="right-section">
                    <NavLink 
                        className="orders-link header-link" 
                        to="/orders" 
                        data-testid="order-link"
                    >
                        <span className="orders-text">Orders</span>
                    </NavLink>

                    <NavLink 
                        className="cart-link header-link" 
                        to="/checkout" 
                        data-testid="cart-link"
                    >
                        <img 
                            className="cart-icon" 
                            src={CartIcon} 
                            data-testid="cart-icon"
                        />
                        <div className="cart-quantity">
                            {totalQuantity}
                        </div>
                        <div className="cart-text">Cart</div>
                    </NavLink>
                </div>
            </div>
        </>);
}