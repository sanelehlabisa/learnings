import { render, screen } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { CartItem } from "./CartItem";

describe(
    "CartItem Component",
    () => {
        let cartItem;
        let loadCart;

        beforeEach(
            () => {
                cartItem = {
                    id: 1,
                    productId: "e43638ce-6aa0-4b85-b27f-e1d07eb678c6",
                    quantity: 6,
                    deliveryOptionId: "1",
                    createdAt: "2025-12-21T13:13:34.055Z",
                    updatedAt: "2025-12-22T06:44:49.449Z",
                    product: {
                        keywords: [
                            "socks",
                            "sports",
                            "apparel"
                        ],
                        id: "e43638ce-6aa0-4b85-b27f-e1d07eb678c6",
                        image: "images/products/athletic-cotton-socks-6-pairs.jpg",
                        name: "Black and Gray Athletic Cotton Socks - 6 Pairs",
                        rating: {
                            stars: 4.5,
                            count: 87
                        },
                        priceCents: 1090,
                        createdAt: "2025-12-21T13:13:34.055Z",
                        updatedAt: "2025-12-21T13:13:34.055Z"
                    }
                }
                loadCart = vi.fn();
            }
        );

        it(
            "displays correct cart data",
            () => {
                render(
                    <CartItem cartItem={cartItem} loadCart={loadCart} />
                )

                expect(
                    screen.getByTestId("product-image")
                ).toHaveAttribute("src", "images/products/athletic-cotton-socks-6-pairs.jpg");

                expect(
                    screen.getByTestId("product-name")
                ).toHaveTextContent("Black and Gray Athletic Cotton Socks - 6 Pairs");

                expect(
                    screen.getByTestId("product-price")
                ).toHaveTextContent("$10.90");

                expect(
                    screen.getByTestId("product-quantity")
                ).toHaveTextContent("Quantity: 6");

                expect(
                    screen.getByTestId("update-quantity-link")
                ).toBeInTheDocument();

                expect(
                    screen.getByTestId("delete-quantity-link")
                ).toBeInTheDocument();

                
            }
        );
    }
);