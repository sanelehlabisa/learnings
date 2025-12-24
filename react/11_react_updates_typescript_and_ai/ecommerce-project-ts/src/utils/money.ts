export function formartMoney(amountCents: number): string {
    const amount = amountCents / 100;
    return `${amount < 0 ? "-" : "" }$${Math.abs(amount).toFixed(2)}`;
}