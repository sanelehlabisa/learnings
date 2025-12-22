import { render, screen } from "@testing-library/react";
import { beforeEach, describe, expect, it } from "vitest";
import { MemoryRouter } from "react-router";
import { CheckoutHeader } from "./CheckoutHeader";

describe(
    "CheckoutHeader Component",
    () => {
        let cart;
        beforeEach(
            () => {
                cart = [
                    {
                        id: 1,
                        productId: "e43638ce-6aa0-4b85-b27f-e1d07eb678c6",
                        quantity: 6,
                        deliveryOptionId: "1",
                        createdAt: "2025-12-21T13:13:34.055Z",
                        updatedAt: "2025-12-22T06:44:49.449Z"
                    },
                    {
                        id: 2,
                        productId: "15b6fc6f-327a-4ec4-896f-486349e85a3d",
                        quantity: 7,
                        deliveryOptionId: "2",
                        createdAt: "2025-12-21T13:13:34.056Z",
                        updatedAt: "2025-12-21T14:19:27.459Z"
                    }
                ];
            }
        );

        it(
            "displays data correctly",
            () => {
                render(
                    <MemoryRouter>
                        <CheckoutHeader cart={cart} />
                    </MemoryRouter>
                );

                expect(
                    screen.getByTestId("root-link")
                ).toHaveAttribute("href", "/");

                expect(
                    screen.getByTestId("return-to-home-link")
                ).toHaveAttribute("href", "/");

                expect(
                    screen.getByTestId("return-to-home-link")
                ).toHaveTextContent("13 items");

                expect(
                    screen.getByTestId("logo-image")
                ).toHaveAttribute("src", "/src/assets/images/logo.png");

                expect(
                    screen.getByTestId("mobile-logo-image")
                ).toHaveAttribute("src", "/src/assets/images/mobile-logo.png");

                expect(
                    screen.getByTestId("checkout-icon")
                ).toHaveAttribute("src", "/src/assets/images/icons/checkout-lock-icon.png");
            }
        );
    }
);