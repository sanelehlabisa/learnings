export function formartMoney(amountCents) {
    return `$${(amountCents / 100).toFixed(2)}`;
}