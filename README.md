# Facebook Marketplace Selling Agent

An AI-powered prompt that generates professional, ready-to-post Facebook Marketplace listings from item photos and basic descriptions.

## What It Does

Give it photos and a short description of what you're selling, and it produces a complete, structured listing with:

- A searchable title with brand and product keywords
- A detailed description covering specs, condition, and flaws
- Setup/moving instructions and dimensions (for furniture and large items)
- A suggested price based on market research
- A recommended Facebook Marketplace category

The agent researches the product online to find the exact brand, model, original retail price, and specs, so you don't have to.

## Usage

Copy the prompt from [`skills/facebook-marketplace-agent.md`](skills/facebook-marketplace-agent.md) and use it as a system prompt in:

- **Claude** - Custom instructions or system prompt
- **ChatGPT** - Create a custom GPT with the prompt as system instructions
- **Gemini** - Create a Gem and paste as instructions

Then provide photos of your item and a basic description (what it is, condition, flaws, original price if known).

## Example

**Input:**
> [photos of leather sectional]
> West Elm sectional, tan leather, right chaise, cat scratches, one spot had cat pee but cleaned it. Original price around $4000

**Output:**

```
TITLE
West Elm Dennes Leather Sectional - Tan Charme Leather, Right Chaise

DESCRIPTION
If this post is up, it's available. Not going to answer questions about whether it's available.

Selling a West Elm "Dennes Leather 2-Piece Chaise Sectional" (right chaise configuration).
Leather: tan, Charme leather.
Original price: $3,999 + tax + shipping.

Condition:
- Fully functional and structurally solid.
- Cosmetic scratches/scuffs on the leather (we have a cat).
- One area had cat urine and has been treated, but there is still a very light color difference.

Setup + moving info:
- 2-piece setup, separates for easier moving.
- Overall dimensions: 102" W x 67" D x 34" H.
- Bring 2 people and a large vehicle (SUV/van/truck).

SUGGESTED PRICE: $1,200
CATEGORY: Furniture > Sofas & Sectionals
```

## License

MIT
