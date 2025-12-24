import { it, expect, describe } from "vitest";
import { formartMoney } from "./money";

describe("formatMoney",
    () => {
        it(
            "formarts 1999 cents as $19.99",
            () => {
                expect(formartMoney(1999)).toBe("$19.99");
            }
        );

        it(
            "displays 2 decimals",
            () => {
                expect(formartMoney(1090)).toBe("$10.90");
                expect(formartMoney(100)).toBe("$1.00");
                expect(formartMoney(0)).toBe("$0.00");
                expect(formartMoney(-999)).toBe("-$9.99");
                expect(formartMoney(-100)).toBe("-$1.00");
            }
        )
    }
);