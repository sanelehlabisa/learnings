import { render, screen } from "@testing-library/react";
import { beforeEach, describe, expect, it } from "vitest";
import { Header } from "./Header";
import { MemoryRouter } from "react-router";

describe(
    "Header Component", 
    () => {
        let cart;

        beforeEach(
            () => {
                cart = [
                    {
                        productId: 'e43638ce-6aa0-4b85-b27f-e1d07eb678c6',
                        quantity: 2,
                        deliveryOptionId: '1'
                    }, 
                    {
                        productId: '15b6fc6f-327a-4ec4-896f-486349e85a3d',
                        quantity: 3,
                        deliveryOptionId: '2'
                    }
                ];
            }
        );

        it(
            "displays the header correctly",
            () => {
                render(
                    <MemoryRouter>
                        <Header cart={cart} />
                    </MemoryRouter>
                );
                
                expect(
                    screen.getByTestId("logo-image")
                ).toHaveAttribute(
                    "src",
                    "/src/assets/images/logo-white.png"
                );

                expect(
                    screen.getByTestId("mobile-logo-image")
                ).toHaveAttribute(
                    "src",
                    "/src/assets/images/mobile-logo-white.png"
                );

                expect(
                    screen.getByTestId("search-icon")
                ).toHaveAttribute(
                    "src",
                    "/src/assets/images/icons/search-icon.png"
                );

                expect(
                    screen.getByTestId("cart-icon")
                ).toHaveAttribute(
                    "src",
                    "/src/assets/images/icons/cart-icon.png"
                );

                expect(
                    screen.getByTestId("search-bar")
                ).toBeInTheDocument();

                expect(
                    screen.getByTestId("search-button")
                ).toBeInTheDocument();

                expect(
                    screen.getByTestId("header-link")
                ).toHaveAttribute("href", "/");

                expect(
                    screen.getByTestId("order-link")
                ).toHaveAttribute("href", "/orders");

                expect(
                    screen.getByTestId("cart-link")
                ).toHaveAttribute("href", "/checkout");

                expect(
                    screen.getByTestId("cart-link")
                ).toHaveTextContent("5")
            }
        );
    }
);