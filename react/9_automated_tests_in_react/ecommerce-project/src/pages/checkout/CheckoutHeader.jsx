import { Link } from "react-router";
import "./CheckoutHeader.css";
import CheckoutLockIcon from "../../assets/images/icons/checkout-lock-icon.png";
import Logo from "../../assets/images/logo.png";
import MobileLogo from "../../assets/images/mobile-logo.png";

export function CheckoutHeader({ cart }) {
    let totalQuantity = 0;
    cart.forEach(
        (cartItem) => {
            totalQuantity += cartItem.quantity;
        }
    );
    return (
        <div className="checkout-header">
            <div className="header-content">
                <div className="checkout-header-left-section">
                    <Link 
                        to="/"
                        data-testid="root-link"
                    >
                        <img 
                            className="logo" 
                            src={Logo}
                            data-testid="logo-image" 
                        />
                        <img 
                            className="mobile-logo" 
                            src={MobileLogo} 
                            data-testid="mobile-logo-image"
                        />
                    </Link>
                </div>

                <div className="checkout-header-middle-section">
                    Checkout (
                        <Link 
                            className="return-to-home-link" 
                            to="/" 
                            data-testid="return-to-home-link"
                        >
                            {totalQuantity} items
                        </Link>
                        )
                </div>

                <div className="checkout-header-right-section">
                    <img 
                        src={CheckoutLockIcon} 
                        data-testid="checkout-icon"
                    />
                </div>
            </div>
        </div>
    );
}