import dayjs from "dayjs";
import { formartMoney } from "../../utils/money";

export function DeliveryOptions({ cartItem, deliveryOptions }) {
    return (
        <div className="delivery-options">
            <div className="delivery-options-title">
                Choose a delivery option:
            </div>
            {
                deliveryOptions.map(
                    (deliveryOption) => {
                        return (
                            <div key={deliveryOption.id} className="delivery-option">
                                <input type="radio"
                                    defaultChecked={deliveryOption.id == cartItem.deliveryOptionId}
                                    className="delivery-option-input"
                                    name={`delivery-option-${cartItem.productId}`} />
                                <div>
                                    <div className="delivery-option-date">
                                        {dayjs(deliveryOption.estimatedDeliveryTimeMs).format("dddd, MMM D")}
                                    </div>
                                    <div className="delivery-option-price">
                                        {(deliveryOption.priceCents > 0) ? (`${formartMoney(deliveryOption.priceCents)} - `) : ("FREE")} Shipping
                                    </div>
                                </div>
                            </div>
                        );
                    }
                )
            }
        </div>
    );
}