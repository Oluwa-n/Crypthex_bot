#creating strategy to view the outputed coin 

#working on the format to be output to user
def format_teyet_data(data):
    msg = (
        "🔥 *TRENDING COIN ANALYSIS*\n"
        "🌐 *Web3 Market Intelligence*\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
    )

    coins = data.get("coins", [])[:5]

    for item in coins:
        coin = item.get("item", {})

        # Basic required fields
        name = coin.get("name", "N/A")
        symbol = coin.get("symbol", "N/A").upper()
        coin_id = coin.get("id", "N/A")
        price_btc = coin.get("price_btc", "N/A")
        rank = coin.get("market_cap_rank", "N/A")
        score = coin.get("score", "N/A")

        # Optional extended CG fields (safe)
        price_change_24h = coin.get("price_change_percentage_24h") or coin.get("price_change_24h")
        high_24h = coin.get("high_24h")
        low_24h = coin.get("low_24h")
        market_cap = coin.get("market_cap")
        volume_24h = coin.get("total_volume") or coin.get("volume_24h")
        supply = coin.get("circulating_supply")
        hashtags = coin.get("categories") or coin.get("hashtags")

        # Link
        cg_link = f"https://www.coingecko.com/en/coins/{coin_id}"

        # Price movement icon
        if isinstance(price_change_24h, (int, float)):
            trend_icon = "🟢" if price_change_24h >= 0 else "🔴"
        else:
            trend_icon = "⚪"

        msg += (
            f"🪙 *{name}*  `{symbol}`\n"
            f"🏷️ ID: `{coin_id}`\n"
            f"🏆 Rank: `#{rank}`\n"
            f"📟 Score: `{score}`\n"
            "━━━━━━━━━━━━━━━━\n"
            f"💰 *Price (BTC):* `{price_btc}`\n"
        )

        if price_change_24h is not None:
            msg += f"{trend_icon} *24h Change:* `{price_change_24h}%`\n"

        if high_24h is not None or low_24h is not None:
            msg += f"🔼 High 24h: `{high_24h}`   🔽 Low 24h: `{low_24h}`\n"

        if market_cap is not None:
            msg += f"💼 Market Cap: `{market_cap}`\n"

        if volume_24h is not None:
            msg += f"📈 24h Volume: `{volume_24h}`\n"

        if supply is not None:
            msg += f"📦 Supply: `{supply}`\n"

        if hashtags:
            tags = ", ".join(hashtags[:5])
            msg += f"🏷️ Tags: `{tags}`\n"

        msg += (
            "━━━━━━━━━━━━━━━━\n"
            f"🔗 [View on CoinGecko]({cg_link})\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        )

    return msg
    
    
#Upgraded version of the format of the coin
#def format_trader_analysis
# app/services/analysis_service.py
def format_coin_data(data):
    """
    Formats trending coin data in a trader-friendly TBI-style format.
    Loops through top 5 coins from CoinGecko API.
    """
    msg = "🔥 *TRENDING COIN ANALYSIS*\n🌐 *Web3 Market Intelligence*\n━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
    
    coins = data.get("coins", [])[:5]
    
    for item in coins:
        coin = item.get("item", {})
        
        # Basic required fields
        name = coin.get("name", "N/A")
        symbol = coin.get("symbol", "N/A").upper() + "USDT"
        coin_id = coin.get("id", "N/A")
        price_usdt = coin.get("price_usd", coin.get("price_btc", "N/A"))
        rank = coin.get("market_cap_rank", "N/A")
        score = coin.get("score", "N/A")
        change_24h = coin.get("price_change_percentage_24h") or coin.get("price_change_24h")
        volume_24h = coin.get("total_volume") or coin.get("volume_24h")
        supply = coin.get("circulating_supply", "N/A")
        
        # Optional technical indicators placeholders
        rsi = coin.get("rsi", "N/A")
        macd = coin.get("macd", "N/A")
        ema = coin.get("ema", {"20": "N/A", "50": "N/A", "200": "N/A"})
        support = coin.get("support", "N/A")
        resistance = coin.get("resistance", "N/A")
        trend = coin.get("trend", "Neutral")  # Bullish / Bearish / Neutral
        
        # Price movement icon
        trend_icon = "🟢" if isinstance(change_24h, (int, float)) and change_24h >= 0 else "🔴"
        
        # Bias suggestion
        if trend.lower() == "bullish" and rsi != "N/A" and rsi < 70:
            bias = "Consider LONG ⚡"
        elif trend.lower() == "bearish" and rsi != "N/A" and rsi > 30:
            bias = "Consider SHORT ⚡"
        else:
            bias = "Neutral / Observe ⚪"
        
        # EMA formatting
        ema_20 = ema.get("20", "N/A")
        ema_50 = ema.get("50", "N/A")
        ema_200 = ema.get("200", "N/A")
        
        # Build message per coin
        msg += (
            f"🪙 *{name} ({symbol})*\n"
            f"💵 Price: `${price_usdt}` {trend_icon}\n"
            f"🏆 Rank: `#{rank}` | 📟 Score: `{score}`\n"
            f"📊 24h Change: `{change_24h}%`\n"
            f"📈 24h Volume: `${volume_24h}`\n"
            f"📦 Circulating Supply: `{supply}`\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"📌 *Technical Analysis*\n"
            f"   🔹 Trend: {trend} {'📈' if trend.lower()=='bullish' else '📉' if trend.lower()=='bearish' else '⚪'}\n"
            f"   🔹 RSI(14): {rsi} {'⚠️ Overbought/oversold' if rsi!='N/A' and (rsi>70 or rsi<30) else ''}\n"
            f"   🔹 MACD: {macd}\n"
            f"   🔹 EMA(20/50/200): {ema_20} / {ema_50} / {ema_200}\n"
            f"   🔹 Support / Resistance: `{support}` / `{resistance}`\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"💡 *Trader Insights*\n"
            f"   ⚡ Bias: **{bias}**\n"
            f"   ⚡ Monitor BOS (Break of Structure)\n"
            f"   ⚡ Entry Zone: Near Support\n"
            f"   ⚡ Avoid chasing tops or bottoms!\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"🔗 [View on CoinGecko](https://www.coingecko.com/en/coins/{coin_id})\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        )
        
    return msg





def format_cmc_data(coins):
    msg = "🔥 *Trending Coin Analysis*\n"
    msg += "=========================\n"

    for coin in coins[:5]:  # Top 5 coins
        name = coin.get('name', 'N/A')
        symbol = coin.get('symbol', 'N/A')
        price = coin.get('quote', {}).get('USD', {}).get('price', 'N/A')
        change_24h = coin.get('quote', {}).get('USD', {}).get('percent_change_24h', 'N/A')
        rank = coin.get('cmc_rank', 'N/A')

        msg += f"📌 *{name} ({symbol})*\n"
        msg += f"💰 Price: ${price:.2f}\n"
        msg += f"📊 24h Change: {change_24h:.2f}%\n"
        msg += f"🏷 Rank: #{rank}\n"
        msg += "━━━━━━━━━━━━━━━━━━\n\n"

    return msg


