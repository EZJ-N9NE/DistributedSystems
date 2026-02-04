const TradeOffer = {
    id: String,
    offeredBy: String,
    offeredTo: String,
    offeredGameId: String,
    requestedGameId: String,
    status: "pending" | "accepted" | "rejected",
    createdAt: Date
};

module.exports = TradeOffer;
