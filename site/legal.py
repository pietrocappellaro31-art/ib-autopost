"""The legal and trust pages (28 Dec 2026): terms, privacy, refunds, the online withdrawal form and accessibility.
Written to be the careful version: nothing here may promise more than the site does. Pietro says a lawyer has read and approved it (28 Dec 2026): change no wording without telling Pietro exactly what changed.
Facts about the seller come from content.SELLER. In the draft an empty one is marked; the launch gate stays shut until it is filled in."""
import html
from urllib.parse import quote

from content import EMAIL, GUARANTEE_DAYS, PRODUCTS, SELLER

E = html.escape
DATE = "28 December 2026"
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
OPEN = "<b>[added before launch]</b>"
DAYS = GUARANTEE_DAYS


def seller():
    rows = [("Seller", E(SELLER["name"])), ("Address", E(SELLER["address"]) + f', {E(SELLER["country"])}' if SELLER["address"] else f'{OPEN}, {E(SELLER["country"])}'),
            ("Email", MAIL)]
    if SELLER["vat"]:   # Pietro, 28 Dec 2026: no VAT number for now, so the page says nothing about one
        rows.insert(2, ("VAT number", E(SELLER["vat"])))
    if SELLER["phone"]:
        rows.append(("Phone", E(SELLER["phone"])))
    return "<ul>" + "".join(f"<li>{k}: {v}</li>" for k, v in rows) + "</ul>"


MODEL = (f"To: {SELLER['name']}, {EMAIL}\n\nI hereby give notice that I withdraw from my contract for the supply of the following digital content:\n\n"
         "Product:\nOrdered on:\nOrder number, if you have it:\nEmail address used at checkout:\nYour name:\nYour address:\nDate:")


def refunds(legal):
    return legal("Legal", "Refunds and <em>withdrawal</em>", DATE, f"""<h2>Our guarantee</h2><p>If a product isn't right for you, tell us within {DAYS} days of buying it and we refund the full price, including any tax you paid. You don't have to give a reason, and it doesn't matter whether you downloaded the files.</p>
<h2>Your right of withdrawal</h2><p>If you are a consumer in the EU or the UK, the law also gives you 14 days from the day of purchase to withdraw from an online contract without giving a reason. Our {DAYS} days cover that period. We never ask you to give this right up.</p>
<p>To use either one, any clear statement is enough:</p><ul><li>the online form: <a href="/cancel/">Withdraw from contract here</a>. We confirm by email that we received it;</li><li>an email to {MAIL};</li><li>the model form at the end of this page, if you prefer it. You don't have to use it.</li></ul>
<p>You are in time if you send your message before the period ends.</p>
<h2>What we refund, and when</h2><p>We refund everything you paid for the product, without delay and at the latest 14 days after we receive your message. The money goes back to the payment method you used, through Payhip, unless you agree to something else. It costs you nothing. If you withdraw, please stop using the files and delete them.</p>
<h2>If something is wrong with a product</h2><p>The legal guarantee of conformity covers digital content. If a file is faulty, incomplete or not what we described, write to us at any time during the period the law gives you. We put it right free of charge, and if we can't, you can get a price reduction or your money back. This does not depend on the {DAYS} days.</p>
<h2>Your legal rights</h2><p>This policy adds to the rights you have by law as a consumer. It does not replace or reduce them.</p>
<h2 id="model">Model withdrawal form</h2><p>Copy this, fill it in and send it to {MAIL}.</p><p class="wd-m">{E(MODEL)}</p>""")


def cancel(hero, draft):
    opts = "".join(f"<option>{E(p['title'].rstrip('.'))}</option>" for p in PRODUCTS )
    href = f"mailto:{EMAIL}?subject={quote('I withdraw from my contract')}&amp;body={quote(MODEL)}"
    return (hero("Your order", f"Within {DAYS} days", "Withdraw from your <em>contract</em>", f"Changed your mind? Two steps, no reason needed. Within {DAYS} days of buying we refund you in full.",
                 '<div class="actions" style="margin-top:32px"><a class="btn" href="#withdraw">Withdraw from contract here</a></div>')
            + f"""<section class="alt lg"><div class="wrap"><div class="wd" id="withdraw" tabindex="-1" data-withdraw data-mail="{EMAIL}"{" data-draft" if draft else ""}>
<form method="post" action="/api/withdraw" novalidate><h2>Your order</h2><p>We use these details only to find your order, confirm your withdrawal and refund you.</p>
<label for="wd-n">Your name</label><input id="wd-n" name="name" autocomplete="name" maxlength="120" required>
<label for="wd-e">Email address <small>for our confirmation. Best is the one you used at checkout</small></label><input id="wd-e" name="email" type="email" autocomplete="email" maxlength="160" required>
<label for="wd-p">What you bought</label><select id="wd-p" name="product" required><option value="">Choose a product</option>{opts}</select>
<label for="wd-o">Order number <small>optional, it is in your receipt</small></label><input id="wd-o" name="order" autocomplete="off" maxlength="80">
<p class="wd__e" role="alert" data-e></p><div class="actions"><button class="btn" type="submit">Continue</button></div></form>
<div data-step="2" hidden><h2 tabindex="-1">Check and confirm</h2><p>I withdraw from my contract for this purchase.</p><dl data-dl></dl><p class="wd__e" role="alert" data-e></p>
<div class="actions"><button class="btn" type="button" data-ok>Confirm withdrawal</button><button class="link" type="button" data-back>Change something</button></div></div>
<div data-step="3" hidden><h2 tabindex="-1" data-h>We have your withdrawal.</h2><p data-m></p><dl data-dl></dl><div class="actions"><button class="btn ghost" type="button" data-save>Save this receipt</button></div></div>
</div><div class="prose" style="margin-top:36px"><h2>What happens next</h2><p>You get an email with what you sent and the date and time we received it. We then refund your original payment method through Payhip, at the latest within 14 days. The full terms are in the <a href="/refunds/">refund policy</a>.</p>
<h2>Prefer to write?</h2><p><a href="{href}">Open an email with the form laid out</a>, or write to {MAIL}. That is just as valid.</p></div></div></section>""")


def terms(legal):
    return legal("Legal", "Terms of <em>use</em>", DATE, f"""<h2>Who you are dealing with</h2>{seller()}<p>Payments and downloads run on Payhip. Your contract for a product is with the seller named above.</p>
<h2>How buying works</h2><p>You choose a product here and press Buy. Payhip shows the total, with any tax, before you pay. The contract is made when Payhip confirms your order, and your files are ready right away. You can correct your details at any point before you pay. The contract is in English. Your receipt arrives by email. Please keep it.</p>
<h2>What you get</h2><p>A personal license to use the files for your own interview preparation, for as long as you like. You may print them. You may not resell them, share the files or post the contents publicly. The PDFs open in any PDF reader. The Excel and Word files need Microsoft Office or a compatible app. There is no copy protection.</p>
<h2>Prices and tax</h2><p>Prices are in US dollars, before tax. Payhip shows the full price with any sales tax or VAT before you pay. There are no subscriptions.</p>
<h2>Withdrawal and refunds</h2><p>You have {DAYS} days to change your mind, for any reason. If you are a consumer in the EU or the UK this includes your 14-day right of withdrawal. <a href="/cancel/">Withdraw from contract here</a>, or see the <a href="/refunds/">refund policy</a>.</p>
<h2>If something is wrong</h2><p>The legal guarantee of conformity for digital content applies to everything we sell. Write to {MAIL} and we put it right.</p>
<h2>Education, not advice</h2><p>Everything here is general education for interview practice. It is not financial, investment, legal, tax, immigration or career advice for your situation. The companies and numbers in the examples are invented unless a source is named. Don't use them to make an investment decision.</p>
<h2>No promise about results</h2><p>The materials help you prepare. They do not promise an interview, an offer, a job or a salary, and what firms ask varies. We don't claim that any question here was or will be asked by a particular firm.</p>
<h2>How the material is made</h2><p>The guides, questions and articles are made with the help of AI tools, from public sources and standard finance methods. The numbers in the worked examples are recalculated by scripts. We correct mistakes when we find them or when you tell us. Dates, laws and visa rules change: always check the official page that we link to.</p>
<h2>No affiliation</h2><p>We are independent. We are not affiliated with, sponsored by or endorsed by any bank, firm, school or training provider. Their names and trademarks belong to them. We use a name only to say which firm or product we are talking about.</p>
<h2>Links to other sites</h2><p>We link to sources and to courses we think are useful. We don't control those sites. If a link ever pays us a commission, it is marked #ad beside the link.</p>
<h2>If you think something here is yours</h2><p>If you believe a text or picture on this site uses your work, or says something wrong about you or your company, write to {MAIL} with the page and the reason. We look at it promptly and take it down or correct it if you are right.</p>
<h2>Who can buy</h2><p>You need to be 18, or have the permission of a parent or guardian, to buy.</p>
<h2>Our responsibility</h2><p>We are responsible for damage we cause on purpose or through gross negligence, for harm to life or health, and wherever the law does not let us limit it. For anything else, and only as far as the law allows, our responsibility is limited to the amount you paid for the product. Nothing in these terms limits your rights as a consumer.</p>
<h2>Complaints, law and courts</h2><p>Please write to {MAIL} first. Most things can be solved with one email. These terms follow the law of Italy. If you are a consumer, you also keep the protection of the mandatory laws of the country where you live, and you can go to the courts there. You can also ask a consumer dispute body for help. We have not signed up to one in advance.</p>
<h2>Changes</h2><p>If we change these terms, the date at the top changes too. A purchase follows the terms that applied on the day you bought.</p>""")


def privacy(legal):
    return legal("Legal", "Privacy <em>policy</em>", DATE, f"""<h2>Who is responsible</h2>{seller()}
<h2>In short</h2><p>No advertising cookies, no profiles, no selling of data. We keep your email if you ask for our emails, and your order if you buy. Everything you do in the quiz, the flashcards, the plan and the calculators stays in your own browser.</p>
<h2>What we use, why, and the legal reason</h2><ul>
<li><b>Your email address</b>, when you ask for a free guide, the weekly email or a "tell me when it's out" notice. We send what you asked for and our weekly email, and some emails mention our paid guides. Nothing is sent until you press the button in the confirmation email. Reason: your consent, which you can take back at any time.</li>
<li><b>Which of our own links you came from</b>, such as the one in our Instagram bio, saved with your sign-up so that we know which posts help. Reason: our legitimate interest in seeing what is useful. You can object.</li>
<li><b>Your order</b>: name, email, country, what you bought and what you paid. We never see your card number. Reason: the contract with you, and tax law.</li>
<li><b>Your withdrawal</b>, if you send one: name, email, product, order number and the time. Reason: our legal duty to accept and confirm it.</li>
<li><b>What you write to us.</b> Reason: answering you.</li>
<li><b>Visit counts.</b> When a page opens, a guide is requested, a quiz or practice round is finished or a Buy button is tapped, we add one to that day's total, with the page, the site or link you came from and the first page you saw. We don't use cookies for this, we don't give you an ID, and we don't store your IP address or anything that points to you. Your browser tab remembers where your visit started and forgets it when you close the tab. If your browser asks sites not to track you, we don't count you at all.</li>
<li><b>Technical data.</b> Our host has to process your IP address to show you a page and to keep the site safe. Reason: our legitimate interest in a site that works.</li></ul>
<h2>What stays in your browser</h2><p>Your progress in the 30-day plan, your interview date, your flashcard marks, your run of daily questions and your choice to stop animations are saved in your own browser, because you asked for them. We never receive them. Clear your browser data and they are gone.</p>
<h2>Our emails</h2><p>Our email service, Kit, can record whether an email was opened and which links in it were tapped. We use that only to see which emails are useful, never to decide a price or to build a profile. If you don't want it, switch off pictures in your email app: the opened signal is a tiny picture. You can also write to us and we delete that history. Every email has an unsubscribe link, and it works at once.</p>
<h2>Who helps us</h2><p>Kit sends the emails. Payhip runs the shop, with Stripe or PayPal for the payment. Cloudflare hosts the site. Google handles our email and the record of withdrawals. Some of them work in the United States or the United Kingdom. Where the law asks for it, transfers rest on an EU adequacy decision or on standard contractual clauses. Payhip, Stripe and PayPal also use some data under their own policies.</p>
<h2>How long we keep it</h2><p>Your email: until you unsubscribe, and after that only what we need to prove your consent and respect your choice. Orders, refunds and withdrawals: as long as tax and consumer law require, in Italy normally ten years for accounting records. Messages: up to two years. Daily totals hold no personal data.</p>
<h2>Your rights</h2><p>You can ask us for a copy of your data, to correct it, delete it, limit its use or hand it over in a common format. You can object to uses based on our legitimate interest, and take back your consent at any time without giving a reason. Write to {MAIL}. We answer within one month, and it is free. You can also complain to your data protection authority. In Italy that is the <a href="https://www.garanteprivacy.it/" rel="noopener">Garante per la protezione dei dati personali</a>.</p>
<p>You don't have to give us any data to read the site. Without an email address we can't send you a guide, and without order details we can't sell you one. We make no automated decisions about you, and we don't sell or share your data for advertising.</p>
<h2>Age</h2><p>Our emails are for people aged 16 and over. If you are younger, please don't sign up. If you think a child did, tell us and we delete the address.</p>
<h2>Changes</h2><p>If this policy changes, the date at the top changes too. If a change matters to you, we tell you by email first.</p>""")


def accessibility(legal):
    return legal("Help", "<em>Accessibility</em>", DATE, f"""<h2>What we aim for</h2><p>Everyone should be able to prepare here. We build to the Web Content Accessibility Guidelines (WCAG) 2.2, level AA. We test it ourselves, and nobody independent has certified it.</p>
<h2>Motion and flashing</h2><p>Some pages have calm animations: a drawing builds up, a card turns, a number counts. We measured them, and nothing on this site flashes more than three times in a second.</p>
<ul><li><b>To stop them all</b>, press "Stop animations" at the bottom of any page or in the menu. Your browser remembers it. The drawings then show finished.</li><li>If your phone or computer is set to reduce motion, the site obeys that by itself.</li><li>Step by step drawings have a Pause button.</li><li>There is no video that starts by itself, and no sound.</li></ul>
<p>If you have photosensitive epilepsy or motion makes you unwell, stop the animations first. If anything here still bothers you, stop using the page and tell us.</p>
<h2>What we do</h2><ul><li>Everything works with a keyboard alone, and you can see where you are.</li><li>Text keeps enough contrast, and you can zoom to 400% without losing anything.</li><li>Pictures that carry meaning have a description, and drawings have their numbers in text.</li><li>Color is never the only signal.</li></ul>
<h2>What is not perfect yet</h2><ul><li>The PDF guides are tagged for screen readers, but we have not tried them with every reader. If one gives you trouble, write to us and we send you the text in another format, free.</li><li>Payhip runs the checkout, so we can't change how it works. If it gives you trouble, write to us and we help you buy another way.</li><li>Wide tables scroll sideways on a small phone.</li></ul>
<h2>Tell us</h2><p>If something doesn't work for you, write to {MAIL} with the page and what happened. We aim to answer within five working days.</p>""")
