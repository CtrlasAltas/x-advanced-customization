#!/usr/bin/env python3
"""Synthetic semantic-DOM fixture; optional Firefox/Chromium smoke test.
Not a live-X or Firefox/Stylus test. SPDX-License-Identifier: GPL-3.0-only
"""
import json
import os
from playwright.sync_api import sync_playwright
from test_config import PALETTES, expand, unscoped_fixture_css

HTML = """<!doctype html><meta charset="utf-8"><title>UserCSS fixture</title>
<style>
.r-1nao33i{color:rgb(231,233,234)} .r-1bwzh9t{color:rgb(113,118,123)}
.r-kemksi{background-color:black} .r-cl2sl0{background-color:rgb(20,20,20)} .r-gu4em3{background-color:rgb(47,51,54)}
.r-l5o3uw{background-color:rgb(29,155,240)} .r-jwli3a{color:white}
.native-posted-hover{background-color:rgb(26,140,216);border-color:rgb(26,140,216);color:white}
.native-posted-hover span,.native-posted-hover svg{color:white}
.r-1roi411{border:1px solid rgb(51,54,57)} svg{fill:currentColor}
</style><div id="react-root"><header role="banner"><nav role="navigation">
  <a href="/notifications"><svg id="navigation-icon" class="r-1nao33i"><path d="M0 0h8v8z"/></svg><span class="r-l5o3uw" id="badge">1</span></a>
  <a id="home" href="/" aria-current="page">Home</a>
  <a id="hover-row" role="link" class="r-1habvwh" href="/explore"><div id="hover-pill" class="r-xyw6el" style="border-radius:9999px;padding:8px">Explore</div></a>
  <a id="grok" href="/i/grok">Grok</a><div><a id="hover-row-variant" role="link" href="/explore"><div id="hover-pill-variant" class="r-xyw6el" style="border-radius:9999px;padding:8px">Explore variant</div></a></div>
  <a id="premium" href="/i/premium_sign_up">Premium</a>
  <a id="compose" data-testid="SideNav_NewTweet_Button" href="/compose/post"><span>Post</span></a>
</nav></header><main role="main"><div data-testid="primaryColumn">
 <div id="ordinary-tabs" role="tablist"><button role="tab" aria-selected="true">Selected<div id="tab-indicator" class="r-hdaws3" style="background-color: rgb(29, 155, 240)"></div></button></div>
 <div id="sticky" class="r-kemksi r-184en5c">Sticky</div>
 <div id="sticky-glass" class="r-1e5uvyk r-5zmot" style="background-color:rgba(0,0,0,.65)">Header</div>
 <div id="timeline-sticky" class="r-1e5uvyk r-5zmot" style="background-color:rgba(0,0,0,.65);backdrop-filter:blur(12px)">
   <div><div class="r-qklmqi r-rull8r"><div class="r-bcqeeo"><nav role="navigation" class="r-ndvcnb r-rull8r"><div><div><div id="timeline-tabs" data-testid="ScrollSnap-List" role="tablist"><button id="timeline-selected" role="tab" aria-selected="true">Selected topic</button><button id="timeline-unselected" role="tab" style="background:transparent">Topic</button></div></div></div><div class="r-1537yvj r-184en5c r-orgf3d"><button id="timeline-prev" class="r-icoktb" style="background:black"><svg id="timeline-prev-icon" class="r-jwli3a" width="12" height="12"><path d="M0 0h8v8z"/></svg></button></div><div data-testid="ScrollSnap-NextButton"><button id="timeline-next" style="background:black">Next</button></div></nav></div><div class="r-1h3ijdo r-bt5hs4"><button id="timeline-add" style="background:transparent">+</button></div></div></div>
 </div>
 <nav role="navigation"><button class="r-icoktb" aria-label="Previous" id="scroll-prev" style="background-color:rgba(15,20,25,.75)"><svg id="prev-icon" style="color:white"><path d="M0 0h8v8z"/></svg></button><button class="r-icoktb" aria-label="Next" disabled><svg id="next-icon" style="color:white"><path d="M0 0h8v8z"/></svg></button></nav>
 <form role="search"><div id="search-shell" class="r-kemksi r-1roi411"><svg id="search-icon" class="r-1bwzh9t"><path d="M0 0h8v8z"/></svg><input id="focused-search" role="combobox" data-testid="SearchBox_Search_Input"></div></form>
 <div id="separator" class="r-gu4em3 r-109y4c4"></div>
 <div class="r-ttdzmv r-1867qdf"><div><div id="poll-select-shell" class="r-rs99b7 r-z2wwpe r-kemksi r-1roi411"><select id="poll-select" class="r-30o5oe r-ttdzmv" style="color:rgb(231,233,234);background:transparent"><option id="poll-selected" selected>1</option><option id="poll-option">2</option><option id="poll-disabled" disabled>3</option></select></div></div>
 <div class="r-ly4kne r-slzeqm"><div id="poll-remove" class="r-kemksi"><button id="poll-destructive" style="color:rgb(244,33,46)">Remove poll</button></div></div>
 <button id="poll-image" class="r-1loqt21 r-1xfd6ze r-sga3zk r-eg6o18" style="background:rgb(32,35,39)">Add image</button>
 <button id="poll-existing-image" class="r-1loqt21 r-1xfd6ze r-sga3zk r-eg6o18" style="background:black"><img alt="Existing picture"></button>
 <button class="r-1ez5h0i r-1peese0"><div id="poll-add" style="color: rgb(29, 155, 240)"><svg id="poll-add-icon" style="color: rgb(29, 155, 240)"><path d="M0 0h8v8z"/></svg></div></button>
 </div><button class="r-184id4b r-1cc1md5"><div id="poll-reply" style="color: rgb(29, 155, 240)">Everyone can reply</div></button>
 <div role="status"><button class="r-l5o3uw" id="status-action"><span>New</span></button></div>
 <div role="status" class="r-1b8bd59 r-1kw4oii"><button class="r-l5o3uw r-1uusn97 r-sdzlij" id="posted-bubble" style="border:1px solid rgb(29,155,240)"><svg id="posted-arrow" width="12" height="12" class="r-jwli3a"><path d="M0 0h8v8z"/></svg><span id="posted-label" class="r-jwli3a">posted</span></button><button id="disabled-posted" class="native-posted-hover" disabled>Disabled</button></div>
 <div role="status" class="native-other-status"><button id="unrelated-native-status" class="native-posted-hover">Other status</button></div>
 <button data-testid="tweetButtonInline" id="disabled-native" aria-disabled="true" style="background-color: rgb(239, 243, 244)"><span>Disabled</span></button>
 <article data-testid="tweet" id="post"><button id="subscribe" class="r-15ysp7h r-4wgw6l" style="background-color: rgb(239, 243, 244)"><span>Subscribe</span></button>
  <div data-testid="User-Name"><span id="primary" style="color: rgb(231, 233, 234)">Fixture name</span><a id="timestamp" style="color: rgb(113, 118, 123)"><time>12m</time></a></div>
  <div data-testid="tweetText" id="bodytext"><span>Example content</span> <a id="link" href="/example">Example link</a></div>
  <div><span id="muted" style="color: rgb(113, 118, 123)">Secondary text</span></div>
  <span id="semantic" style="color: rgb(249, 24, 128)">Semantic indicator</span>
  <svg id="inline-icon" class="r-1bwzh9t r-ad9o1y"><path d="M0 0h8v8z"/></svg>
  <button class="r-12sks89 r-ad9o1y"><span id="inline-action" style="color: rgb(29, 155, 240)">Translate example</span></button>
  <nav role="navigation" style="display:flex;gap:8px"><div id="media-tabs" data-testid="ScrollSnap-List" role="tablist">Images</div>
    <button id="carousel-prev" class="r-icoktb" aria-label="Previous" style="background:rgba(15,20,25,.75) linear-gradient(black,black);filter:brightness(.5);border:1px solid transparent;border-radius:50%;width:32px;height:32px;position:relative"><div style="background:black;color:white;"><svg id="carousel-prev-icon" style="color:white;width:16px;height:16px"><path d="M0 0h8v8z"/></svg></div></button>
    <button id="carousel-next" data-testid="ScrollSnap-NextButton" aria-label="Next" style="background:rgba(15,20,25,.75);border-radius:50%;width:32px;height:32px"><span style="color:white"><svg id="carousel-next-icon" style="color:white;width:16px;height:16px"><path d="M0 0h8v8z"/></svg></span></button>
    <button id="carousel-disabled" aria-label="Previous" aria-disabled="true" style="background:black;opacity:.5"><svg id="carousel-disabled-icon" style="color:white;width:16px;height:16px"><path d="M0 0h8v8z"/></svg></button>
    <style>#carousel-prev::before {content:"";position:absolute;inset:0;background:rgba(0,0,0,.8);border-radius:50%;pointer-events:none} #carousel-prev:hover {background:black} #carousel-prev:hover div {background:black;color:white}</style>
  </nav>
  <div data-testid="videoPlayer"><button aria-label="Previous" style="background-color:rgba(15,20,25,.75)"><svg id="video-icon" style="color:white"><path d="M0 0h8v8z"/></svg></button></div>
  <div role="link"><div id="notes-header" class="r-1kqtdi0 r-1mmae3n r-3o4zer r-eg6o18 r-g2wdr4" style="background:rgb(22,24,28)">Readers proposed context</div></div>
  <div id="avatar" class="r-kemksi">Avatar background</div>
  <button data-testid="removeBookmark"><div id="bookmark-active" style="color:rgb(29,155,240)"><svg id="bookmark-icon"><path d="M0 0h8v8z"/></svg></div></button>
  <button id="tweet-more" class="r-fdjqy7 r-16dba41" style="color: rgb(29, 155, 240)">Show more</button>
  <svg id="gold-verification" role="img" data-testid="icon-verified" class="r-3t4u6i r-f9ja8p" style="color:rgb(231,175,0)"><path d="M0 0h8v8z"/></svg><svg id="gray-verification" role="img" data-testid="icon-verified" class="r-3t4u6i r-f9ja8p" style="color:rgb(130,154,171)"><path d="M0 0h8v8z"/></svg><svg id="unrelated-brand" role="img" class="r-1cvl2hr" style="color:rgb(29,155,240)"><path d="M0 0h8v8z"/></svg><a><svg id="verification" role="img" class="r-1cvl2hr r-3t4u6i r-f9ja8p" style="color: rgb(29, 155, 240)"><path d="M0 0h8v8z"/></svg></a>
 </article>
 <input id="input" type="text" placeholder="Example" value="Example">
 <button data-testid="tweetButton" id="button"><span>Action</span></button>
 <button data-testid="tweetButtonInline" id="disabled" disabled style="background-color: rgb(100, 100, 100)">Disabled</button>
 </div><aside data-testid="sidebarColumn"><section>Sidebar</section><nav role="navigation"><div data-testid="ScrollSnap-List">Outside feed</div><button id="sidebar-carousel" aria-label="Next" style="background:black">Next</button><button id="sidebar-carousel-other" style="background:black">Other</button></nav><h2 id="sidebar-title" class="r-jwli3a">Heading</h2><svg id="sidebar-verification" role="img" data-testid="icon-verified" class="r-1cvl2hr" style="color:rgb(29,155,240)"><path d="M0 0h8v8z"/></svg><div data-testid="UserCell"><button id="native-follow" style="background-color: rgb(239, 243, 244)"><span>Follow</span></button></div><nav aria-label="Footer" id="footer">Footer</nav></aside>
 <section role="region">
 <div id="settings-header" class="r-1e5uvyk r-1h3ijdo r-5zmot" style="background-color:rgba(0,0,0,.65)">Header</div>
 <div role="tablist"><div class="r-g2wdr4"><div id="settings-indicator" class="r-184en5c r-1p0dtai r-633pao" style="border-right:2px solid rgb(29,155,240)">Setting</div></div></div>
 <div class="r-1rnoaur r-1p0dtai"><div id="drafts" class="r-16y2uox r-kemksi">Drafts</div></div>
 <div id="article-start" class="r-kemksi r-jzhu7e r-1xk7izq"><a id="write" role="link" href="/compose/articles" class="r-1j93nrh r-k200y" style="background-color: rgb(29, 155, 240)"><span>Write</span></a></div>
 </section>
 <div data-testid="primaryColumn" class="r-th6na"><div class="css-g5y9jx"><div class="app"><div id="creator" style="background:black"><div id="creator-inner" style="background:black"><div id="creator-deep" style="background:black"><div><div id="creator-deeper" style="background:black"><h2 id="creator-heading" style="--x-fg-primary:white;color:var(--x-fg-primary)">Creator</h2><p id="creator-title" style="color:white">Programs</p><button><div id="creator-badge" style="background:rgb(38,38,38)">Status</div></button><div data-testid="videoPlayer"><div id="creator-video" style="background:black"><button>Play</button></div></div></div></div></div></div></div></div></div></div>
 </main><div role="dialog" id="popup">Example popup
 <div id="resilient-search" class="r-1777fci r-1phboty r-rs99b7 r-sdzlij r-1roi411 r-kemksi" style="border:1px solid rgb(29,155,240);background:black"><div class="r-1phboty r-42olwf r-rs99b7" style="background:black"><div><div class="r-1dqbpge" style="background:black;outline:1px solid blue"><div class="css-146c3p1 r-16dba41" style="background:black;box-shadow:0 0 0 2px blue"><input id="modal-search-input" class="r-30o5oe r-1c4vpko r-1dz5y72" style="background:black" placeholder="Search GIFs"></div></div></div></div></div>
 <div id="modal-inner" class="r-cl2sl0 r-1867qdf">Inner</div><div data-testid="tweetPhoto"><div id="modal-media" class="r-cl2sl0 r-1867qdf">Media</div></div>
 <div data-testid="sheetDialog"><div id="timeline-row" class="r-kemksi r-1el8sus r-1mmae3n">Timeline</div></div>
 <button><div id="done" style="color: rgb(29, 155, 240)">Done</div></button>
 <div id="checkbox" class="r-d045u9 r-l5o3uw r-vhj8yc">Checked</div>
 <div data-testid="mask" id="mask" style="background-color:rgba(91,112,131,.4)"></div>
 </div>
 <div data-testid="HoverCard"><button id="account-row" data-testid="UserCell" role="button" style="background:rgb(22,24,28)">Account</button><div id="account-divider" class="r-gu4em3" role="separator"></div><a id="account-menu" role="menuitem" href="/settings" style="background:rgb(22,24,28)">Manage</a></div>
 <div class="r-12vffkv"><div class="r-12vffkv"><div class="r-173mn98 r-1va2g9v"><button id="initial-chat-launcher" role="button" aria-label="Chat" class="r-173mn98 r-1e5uvyk r-5zmot" style="background-color:rgba(0,0,0,.65);border:1px solid rgb(75,78,82);backdrop-filter:blur(12px)"><svg id="initial-chat-icon" class="r-1nao33i"><path d="M0 0h8v8z"/></svg></button></div></div></div>
 <button id="ordinary-chat-button" aria-label="Chat" style="background-color:rgba(0,0,0,.65)">Chat</button>
 <div data-testid="GrokDrawer"><div><div><div id="grok-composer" class="bg-primary" style="background:black"><div id="grok-input" role="textbox" class="text-primary" contenteditable="true" style="--x-fg-primary:white;color:var(--x-fg-primary)">Ask</div><div><button id="grok-muted" class="text-secondary" style="color:#999;background:transparent">Mode</button><button id="grok-voice" class="voice-action" style="background:white;color:black"><span><svg id="grok-voice-icon" role="img" style="color:black"><path d="M0 0h8v8z"/></svg></span></button></div></div></div></div></div>
 <div data-testid="toast" role="alert" class="r-l5o3uw" id="bookmark-toast"><div id="toast-text" style="color:white">Bookmark added</div><button id="toast-action" style="color:white">Add to folder</button></div>
 <div data-testid="toast" role="alert" id="error-toast" style="background:rgb(244,33,46)">An error occurred</div>
 <div role="tooltip" id="bookmark-tooltip" style="background:rgb(77,77,77);color:white">Remove from bookmarks</div>
 <div role="dialog" id="premium-dialog"><div id="premium-header" style="background:rgb(20,20,20)"><button aria-label="Close">Close</button><span class="text-primary" id="premium-title" style="color:white">Subscription</span><div><span class="bg-primary" id="premium-thumb" style="background:rgba(255,255,255,.1)"></span><span role="radio" aria-checked="true" class="text-secondary" id="premium-active" style="color:white">Monthly</span><span role="radio" aria-checked="false" class="text-secondary" id="premium-inactive" style="color:#999">Annual</span></div></div><ul role="list"><li><div><div><button id="premium-secondary" class="text-primary" style="background:rgb(38,38,38);color:white"><span>Choose</span></button></div></div></li><li><div><div><button id="premium-featured" style="background:linear-gradient(white,#ddd);color:black"><span id="premium-featured-text">Choose featured</span></button></div></div><button id="premium-info" style="background:transparent">Info</button></li></ul></div>
 <div role="dialog" id="schedule-dialog"><div class="r-1h3ijdo"><div class="r-s8bhmr"><div><button id="schedule-confirm" class="r-15ysp7h r-4wgw6l" style="background-color: rgb(239, 243, 244)"><span id="schedule-confirm-text" style="color:rgb(231,233,234)">Confirm</span></button></div></div></div>
 <div role="group"><div id="schedule-select-shell" class="r-1roi411 r-rs99b7 r-z2wwpe r-kemksi" style="border-radius:4px"><svg id="schedule-select-arrow" class="r-1bwzh9t"><path d="M0 0h8v8z"/></svg><select id="schedule-select" class="r-30o5oe r-ttdzmv"><option selected>January</option><option id="schedule-option">February</option></select></div></div></div>
 <div role="dialog" id="profile-dialog"><div class="r-1h3ijdo"><div class="r-s8bhmr"><button id="profile-save" class="r-15ysp7h r-4wgw6l" aria-disabled="true" style="background-color: rgb(239, 243, 244)"><span id="profile-save-text" style="color:rgb(231,233,234)">Save</span></button></div></div>
 <div id="profile-edit-card" class="r-1xfd6ze r-g2wdr4 r-labphf" style="background:rgb(22,24,28)"><button id="profile-edit-photo" class="r-1qi8awa r-2yi16" style="background-color: rgb(51, 54, 57)"><span>Edit photo</span></button></div>
 <div id="profile-input-shell" class="r-1roi411" style="border-radius:4px"><input id="profile-input" class="r-30o5oe r-homxoj" value="Name"></div><div id="profile-bio-shell" class="r-1roi411" style="border-radius:4px"><textarea id="profile-bio" class="r-30o5oe r-homxoj">Bio</textarea></div></div>
 <div role="dialog" id="offer-dialog"><div id="offer-panel" class="bg-primary dark:bg-secondary" style="background:rgb(20,20,20);color:white"><div><div><span id="offer-price" class="text-primary" style="color:white">1</span></div><div><button id="offer-cta" style="background:white;color:black"><span id="offer-cta-label" style="color:black">Choose</span></button></div><button id="offer-details" class="text-primary" style="background:transparent;color:white">Details</button></div><ul><li><span class="text-primary">Feature</span><span id="offer-description" class="text-secondary" style="color:rgb(153,153,153)">Description</span><span id="offer-art" style="background:white">Logo art</span></li></ul></div></div>
 <div role="dialog" id="media-dialog"><div id="media-layout" class="r-11yh6sk r-18u37iz r-buy8e9" style="background:rgba(0,0,0,.9)"><div class="r-16y2uox r-1wbh5a2"><div id="media-canvas" class="r-11yh6sk r-buy8e9" style="background-color:rgba(0, 0, 0, 0.9)"><div data-testid="tweetPhoto" id="viewer-photo" style="background:rgb(20,20,20)"><div data-testid="videoPlayer"><button id="viewer-video-button" class="r-1qi8awa r-2yi16 r-sdzlij" style="background-color: rgba(0, 0, 0, 0.75)"><svg id="viewer-video-icon" style="color:white"><path d="M0 0h8v8z"/></svg></button></div></div><button id="viewer-next" aria-label="Next photo" style="background:rgb(0,0,0)"><svg id="viewer-next-icon" width="12" height="12" style="color:white"><path d="M0 0h8v8z"/></svg></button><button id="viewer-close" class="r-1qi8awa r-2yi16 r-sdzlij" style="background-color: rgba(0, 0, 0, 0.75)"><svg id="viewer-icon" style="color:white"><path d="M0 0h8v8z"/></svg></button><div role="group" class="r-10m99ii r-h3s6tt"><button data-testid="reply"><div id="viewer-action" style="color: rgb(255, 255, 255)"><svg id="viewer-action-icon"><path d="M0 0h8v8z"/></svg><span id="viewer-count">10</span></div></button><button data-testid="unlike"><div id="viewer-liked" style="color: rgb(249, 24, 128)">Liked</div></button><button data-testid="unretweet"><div id="viewer-reposted" style="color: rgb(0, 186, 124)">Reposted</div></button></div></div></div><div id="media-replies" class="r-1dqxon3 r-1hycxz r-th6na r-kemksi"></div></div></div>
 <div id="shadow-host"></div><div id="foreign-host"></div>
 <div data-testid="Dropdown"><div class="r-18u37iz r-1awozwy"><a id="menu-link" role="link" href="/settings">Settings</a></div><div id="menu-separator" role="separator" class="r-gu4em3"></div></div>
</div>"""

def rgb(hex_value):
    vals = [int(hex_value[i:i+2],16) for i in [1,3,5]]
    return f"rgb({vals[0]}, {vals[1]}, {vals[2]})"

def test():
    palettes = json.loads(PALETTES.read_text(encoding="utf-8"))
    with sync_playwright() as pw:
        engine = os.environ.get("BROWSER_ENGINE", "firefox")
        launcher = getattr(pw, engine)
        launch_args = {"headless": True}
        if os.environ.get("BROWSER_PATH"):
            launch_args["executable_path"] = os.environ["BROWSER_PATH"]
        browser = launcher.launch(**launch_args)
        page = browser.new_page(viewport={"width": 900, "height": 700})
        def load(params):
            page.set_content(HTML)
            page.add_style_tag(content=unscoped_fixture_css(expand(params)))
        def value(selector, prop):
            return page.locator(selector).evaluate("(e,p)=>getComputedStyle(e).getPropertyValue(p).trim()", prop)
        for key,palette in palettes.items():
            load({"xacPreset":key,"glass-mode":"on" if palette.get("glass") else "off"})
            c = palette["colors"]
            assert value("html","background-color") == rgb(c[0]), key
            # Gradients / glow only for Cyber Butterfly. The layer must
            # revert to pre-existing author values for every other preset.
            for target in ("html","#post","#button","#compose","#posted-bubble","#timeline-sticky"):
                actual=value(target,"background-image")
                assert ("gradient(" in actual) == palette.get("glass",False),(key,target,actual)
            assert (value("#button","box-shadow")!="none") == palette.get("glass",False),key
            assert value("#avatar","background-image")=="none",key
            assert value("#disabled","background-image")=="none",key
            if palette.get("glass"):
                assert value("#button","color")==rgb(palette["button_text"]),key

            assert value("#post","background-color") == rgb(c[1]), key
            assert value("#button","background-color") == rgb(c[2]), key
            assert value("#primary","color") == rgb(c[3]), key
            assert value("#muted","color") == rgb(c[4]), key
            assert value("#link","color") == rgb(palette.get("link", c[2])), key
            assert value("#popup","background-color") == rgb(c[1]), key
            assert value("#home","background-color") == rgb(c[6]), key
            assert value("#disabled","background-color") == "rgb(100, 100, 100)", key
            assert value("#semantic","color") == "rgb(249, 24, 128)", key
            assert value("#grok","display") != "none", key
            assert value("#navigation-icon","fill") == rgb(c[3]), key
            assert value("#search-icon","fill") == rgb(c[4]), key
            assert value("#sidebar-title","color") == rgb(c[3]), key
            assert value("#sticky","background-color") == rgb(c[1]), key
            assert value("#search-shell","background-color") == rgb(c[1]), key
            assert value("#search-shell","border-top-color") == rgb(c[5]), key
            assert value("#separator","background-color") == rgb(c[5]), key
            assert value("#tab-indicator","background-color") == rgb(c[2]), key
            assert value("#status-action","background-color") == rgb(c[2]), key
            assert value("#posted-bubble","background-color") == rgb(c[2]), key
            assert value("#posted-label","color") == value("#button","color"), key
            assert value("#posted-arrow","fill") == value("#button","color"), key
            assert value("#disabled-posted","background-color") == "rgb(26, 140, 216)", key
            assert value("#unrelated-native-status","background-color") == "rgb(26, 140, 216)", key
            assert value("#native-follow","background-color") == rgb(c[2]), key
            assert value("#disabled-native","background-color") == rgb(c[6]), key
            assert value("#avatar","background-color") == "rgb(0, 0, 0)", key
            assert value("#verification","fill") == rgb(c[2]), key
            assert value("#sidebar-verification","fill") == rgb(c[2]), key
            assert value("#gold-verification","fill") == "rgb(231, 175, 0)", key
            assert value("#gray-verification","fill") == "rgb(130, 154, 171)", key
            assert value("#unrelated-brand","fill") == "rgb(29, 155, 240)", key
            assert value("#sticky-glass","background-color") != "rgba(0, 0, 0, 0.65)", key
            assert value("#initial-chat-launcher","background-color") == rgb(c[1]), key
            assert value("#initial-chat-launcher","border-top-color") == rgb(c[5]), key
            assert value("#initial-chat-icon","fill") == rgb(c[3]), key
            assert value("#initial-chat-launcher","backdrop-filter") == "blur(12px)", key
            assert value("#ordinary-chat-button","background-color") == "rgba(0, 0, 0, 0.65)", key
            assert value("#timeline-sticky","background-color") == value("#sticky-glass","background-color"), key
            assert value("#timeline-sticky","backdrop-filter") == "blur(12px)", key
            assert value("#timeline-tabs","background-color") == "rgba(0, 0, 0, 0)", key
            assert value("#timeline-add","background-color") == "rgba(0, 0, 0, 0)", key
            assert value("#timeline-prev","background-color") == rgb(c[2]), key
            assert value("#timeline-next","background-color") == rgb(c[2]), key
            assert value("#timeline-prev-icon","fill") == value("#button","color"), key
            assert value("#sidebar-carousel","background-color") == rgb(c[2]), key
            assert value("#sidebar-carousel-other","background-color") == "rgb(0, 0, 0)", key
            assert value("#timeline-unselected","background-color") == "rgba(0, 0, 0, 0)", key
            assert "/ 0.65)" in value("#timeline-selected","background-color"), key
            assert value("#timeline-selected","color") == rgb(c[7]), key
            assert value("#ordinary-tabs","background-color") == rgb(c[1]), key
            assert value("#media-tabs","background-color") == rgb(c[1]), key
            assert value("#scroll-prev","background-color") == rgb(c[1]), key
            assert value("#prev-icon","fill") == rgb(c[3]), key
            assert value("#next-icon","fill") == rgb(c[4]), key
            assert value("#carousel-prev","background-color") == rgb(c[2]), key
            assert value("#carousel-next","background-color") == rgb(c[2]), key
            assert value("#carousel-prev","background-image") == "none", key
            assert value("#carousel-prev","filter") == "none", key
            assert value("#carousel-prev-icon","fill") == value("#button span","color"), key
            assert value("#carousel-next-icon","fill") == value("#button span","color"), key
            assert value("#carousel-prev div","background-color") == "rgba(0, 0, 0, 0)", key
            assert page.locator("#carousel-prev").evaluate("(e)=>getComputedStyle(e,'::before').backgroundColor") == "rgba(0, 0, 0, 0)", key
            assert value("#carousel-disabled","background-color") == rgb(c[1]), key
            assert value("#carousel-disabled","opacity") == "0.5", key
            assert value("#carousel-disabled-icon","fill") == rgb(c[4]), key
            assert value("#timestamp","color") == rgb(c[4]), key
            assert value("#inline-icon","fill") == rgb(c[4]), key
            assert value("#inline-action","color") == rgb(palette.get("link", c[2])), key
            assert value("#video-icon","fill") == "rgb(255, 255, 255)", key
            assert value("#modal-inner","background-color") == rgb(c[1]), key
            assert value("#modal-media","background-color") == "rgb(20, 20, 20)", key
            assert value("#timeline-row","background-color") == rgb(c[1]), key
            assert value("#drafts","background-color") == rgb(c[1]), key
            assert value("#article-start","background-color") == rgb(c[1]), key
            assert value("#creator","background-color") == rgb(c[1]), key
            assert value("#creator-inner","background-color") == rgb(c[1]), key
            assert value("#creator-deep","background-color") == rgb(c[1]), key
            assert value("#creator-heading","color") == rgb(c[3]), key
            assert value("#creator-deeper","background-color") == rgb(c[1]), key
            assert value("#creator-title","color") == rgb(c[3]), key
            assert value("#creator-badge","background-color") == "rgb(38, 38, 38)", key
            assert value("#creator-video","background-color") == "rgb(0, 0, 0)", key
            assert value("#poll-select-shell","background-color") == rgb(c[1]), key
            assert value("#poll-select","color") == rgb(c[3]), key
            assert value("#poll-option","color") == rgb(c[3]), key
            assert value("#poll-option","background-color") == rgb(c[1]), key
            assert value("#poll-selected","background-color") == rgb(c[6]), key
            assert value("#poll-disabled","color") == rgb(c[4]), key
            page.locator("#poll-select").focus()
            assert value("#poll-select-shell","border-top-color") == rgb(c[2]), key
            assert value("#poll-remove","background-color") == rgb(c[1]), key
            assert value("#poll-destructive","color") == "rgb(244, 33, 46)", key
            assert value("#poll-image","background-color") == rgb(c[6]), key
            assert value("#poll-existing-image","background-color") == "rgb(0, 0, 0)", key
            assert value("#poll-add-icon","fill") == rgb(palette.get("link", c[2])), key
            assert value("#poll-reply","color") == rgb(palette.get("link", c[2])), key
            assert value("#bookmark-icon","fill") == rgb(c[2]), key
            assert value("#tweet-more","color") == rgb(palette.get("link", c[2])), key
            assert value("#bookmark-toast","background-color") == rgb(c[2]), key
            assert value("#toast-text","color") == value("#button","color"), key
            assert value("#toast-action","color") == value("#button","color"), key
            assert value("#error-toast","background-color") == "rgb(244, 33, 46)", key
            assert value("#bookmark-tooltip","background-color") == rgb(c[1]), key
            assert value("#premium-header","background-color") == rgb(c[0]), key
            assert value("#premium-title","color") == rgb(c[3]), key
            assert value("#premium-thumb","background-color") == rgb(c[6]), key
            assert value("#premium-active","color") == rgb(c[7]), key
            assert value("#premium-inactive","color") == rgb(c[4]), key
            assert value("#premium-secondary","background-color") == rgb(c[6]), key
            assert value("#premium-featured","background-color") == rgb(c[2]), key
            assert value("#premium-featured","background-image") == "none", key
            assert value("#premium-featured-text","color") == value("#button","color"), key
            assert value("#premium-info","background-color") == "rgba(0, 0, 0, 0)", key
            assert value("#schedule-select-shell","background-color") == rgb(c[1]), key
            assert value("#schedule-select-shell","border-top-left-radius") == "4px", key
            assert value("#schedule-select","color") == rgb(c[3]), key
            assert value("#schedule-option","background-color") == rgb(c[1]), key
            assert value("#schedule-select-arrow","fill") == rgb(c[4]), key
            page.locator("#schedule-select").focus()
            assert value("#schedule-select-shell","border-top-color") == rgb(c[2]), key
            assert value("#schedule-select-arrow","fill") == rgb(c[2]), key
            assert value("#schedule-confirm","background-color") == rgb(c[2]), key
            assert value("#schedule-confirm-text","color") == value("#button","color"), key
            assert value("#profile-save","background-color") == rgb(c[6]), key
            assert value("#profile-save-text","color") == rgb(c[7]), key
            assert value("#profile-save","background-color") != "rgb(239, 243, 244)", key
            assert value("#profile-edit-card","background-color") == rgb(c[6]), key
            assert value("#profile-edit-photo","background-color") == rgb(c[2]), key
            assert value("#profile-input-shell","border-top-left-radius") == "4px", key
            assert value("#profile-bio-shell","border-top-left-radius") == "4px", key
            page.locator("#profile-bio").focus()
            assert value("#profile-bio-shell","border-top-color") == rgb(c[2]), key
            assert value("#offer-panel","background-color") == rgb(c[0]), key
            assert value("#offer-price","color") == rgb(c[3]), key
            assert value("#offer-description","color") == rgb(c[4]), key
            assert value("#offer-cta","background-color") == rgb(c[2]), key
            assert value("#offer-cta-label","color") == value("#button","color"), key
            assert value("#offer-details","background-color") == "rgba(0, 0, 0, 0)", key
            assert value("#offer-art","background-color") == "rgb(255, 255, 255)", key
            assert value("#media-layout","background-color") == value("#media-canvas","background-color"), key
            assert value("#media-canvas","background-color") == rgb(c[0]), key
            assert value("#media-replies","background-color") == rgb(c[1]), key
            assert value("#viewer-photo","background-color") == "rgb(20, 20, 20)", key
            assert value("#viewer-close","background-color") == rgb(c[1]), key
            assert value("#viewer-next","background-color") == rgb(c[1]), key
            assert value("#viewer-next-icon","fill") == rgb(c[3]), key
            assert value("#viewer-icon","fill") == rgb(c[3]), key
            assert value("#viewer-action-icon","fill") == rgb(c[3]), key
            assert value("#viewer-count","color") == rgb(c[3]), key
            assert value("#viewer-liked","color") == "rgb(249, 24, 128)", key
            assert value("#viewer-reposted","color") == "rgb(0, 186, 124)", key
            assert value("#viewer-video-button","background-color") == "rgba(0, 0, 0, 0.75)", key
            assert value("#viewer-video-icon","fill") == "rgb(255, 255, 255)", key
            page.locator("#viewer-close").hover()
            assert value("#viewer-close","background-color") == rgb(c[6]), key
            assert value("#viewer-icon","fill") == rgb(c[7]), key
            assert value("#notes-header","background-color") == rgb(c[6]), key
            assert value("#notes-header","color") == rgb(c[7]), key
            page.locator("#notes-header").evaluate("(e)=>e.classList.remove('r-g2wdr4')")
            assert value("#notes-header","background-color") == rgb(c[6]), key
            assert value("#grok-composer","background-color") == rgb(c[0]), key
            assert value("#grok-input","color") == rgb(c[3]), key
            assert value("#grok-muted","color") == rgb(c[4]), key
            assert value("#grok-muted","background-color") == "rgba(0, 0, 0, 0)", key
            assert value("#grok-voice","background-color") == rgb(c[2]), key
            assert value("#grok-voice-icon","fill") == value("#button","color"), key
            assert value("#account-divider","background-color") == rgb(c[5]), key
            assert value("#resilient-search","background-color") == rgb(c[1]), key
            # Reproduce X's observed focus-time generated class replacement.
            page.locator("#modal-search-input").focus()
            page.locator("#resilient-search").evaluate("(e)=>{e.className='r-native-focus';e.style.borderColor='rgb(29,155,240)'}")
            assert value("#resilient-search","background-color") == rgb(c[1]), key
            assert value("#resilient-search","border-top-color") == rgb(c[2]), key
            assert value("#resilient-search","box-shadow") != "none", key
            assert value("#modal-search-input","outline-style") == "none", key
            assert value("#modal-search-input","background-color") == "rgba(0, 0, 0, 0)", key
            assert value("#resilient-search .r-1dqbpge","outline-style") == "none", key
            assert value("#resilient-search .css-146c3p1","box-shadow") == "none", key
            page.locator("#resilient-search > div").evaluate("(e)=>e.classList.remove('r-rs99b7')")
            assert value("#resilient-search","background-color") == rgb(c[1]), key
            assert value("#resilient-search","border-top-color") == rgb(c[2]), key
            assert value("#resilient-search .r-1dqbpge","outline-style") == "none", key
            assert value("#account-row","background-color") == rgb(c[1]), key
            page.locator("#account-row").hover()
            assert value("#account-row","background-color") != "rgb(22, 24, 28)", key
            page.locator("#account-menu").hover()
            assert value("#account-menu","background-color") != "rgb(22, 24, 28)", key
            assert value("#settings-header","background-color") != "rgba(0, 0, 0, 0.65)", key
            assert value("#settings-indicator","border-right-color") == rgb(c[2]), key
            assert value("#subscribe","background-color") == rgb(c[2]), key
            assert value("#write","background-color") == rgb(c[2]), key
            assert value("#done","color") == rgb(palette.get("link", c[2])), key
            assert value("#checkbox","background-color") == rgb(c[2]), key
            page.locator("#focused-search").focus()
            assert value("#search-shell","border-top-color") == rgb(c[2]), key
            assert value("#focused-search","outline-style") == "none", key
            assert value("#search-shell","border-top-left-radius") == "9999px", key
            page.locator("#button").focus()
            assert value("#search-shell","border-top-color") == rgb(c[5]), key
            page.keyboard.press("Shift+Tab")
            # Keyboard focus stays visible on an ordinary input/button (not a square inside the search pill).
            assert page.evaluate("document.activeElement.matches(':focus-visible')"), key
            page.locator("#hover-pill").hover()
            assert value("#hover-row","background-color") == "rgba(0, 0, 0, 0)", key
            assert value("#hover-pill","background-color") != "rgba(0, 0, 0, 0)", key
            assert value("#hover-pill","border-top-left-radius") == "9999px", key
            page.locator("#hover-pill-variant").hover()
            assert value("#hover-row-variant","background-color") == "rgba(0, 0, 0, 0)", key
            assert value("#hover-pill-variant","background-color") != "rgba(0, 0, 0, 0)", key
            assert value("#menu-separator","background-color") == rgb(c[5]), key
            page.locator("#menu-link").hover()
            assert value("#menu-link","background-color") != "rgba(0, 0, 0, 0)", key
            for control in ("#timeline-prev","#timeline-next","#sidebar-carousel","#carousel-prev"):
                btn=page.locator(control)
                btn.hover()
                hover=value(control,"background-color")
                assert hover != "rgb(0, 0, 0)", (key,control)
                page.mouse.down()
                assert value(control,"background-color") != hover, (key,control)
                page.mouse.up()
            page.locator("#viewer-next").hover()
            assert value("#viewer-next","background-color") == rgb(c[6]), key
            assert value("#viewer-next-icon","fill") == rgb(c[7]), key
            page.mouse.down()
            assert value("#viewer-next","background-color") != rgb(c[6]), key
            page.mouse.up()
            page.locator("#carousel-prev").hover()
            assert value("#carousel-prev","background-color") != "rgb(0, 0, 0)", key
            assert value("#carousel-prev-icon","fill") == value("#button span","color"), key
            assert value("#carousel-prev div","background-color") == "rgba(0, 0, 0, 0)", key
            # Simulate the native hover class replacement reported on live X.
            posted = page.locator("#posted-bubble")
            posted.hover()
            posted.evaluate("(e)=>e.classList.replace('r-l5o3uw','native-posted-hover')")
            hover_color = value("#posted-bubble","background-color")
            assert hover_color != "rgb(26, 140, 216)", key
            assert hover_color == value("#posted-bubble","border-top-color"), key
            assert value("#posted-label","color") == value("#button","color"), key
            assert value("#posted-arrow","fill") == value("#button","color"), key
            page.mouse.down()
            assert value("#posted-bubble","background-color") != "rgb(26, 140, 216)", key
            assert value("#posted-bubble","background-color") != hover_color, key
            assert value("#posted-bubble","background-color") == value("#posted-bubble","border-top-color"), key
            page.mouse.up()
            page.mouse.move(899,699)
        # Header controls are independent of wallpaper and non-timeline headers.
        for opacity, blur in ((0,0),(25,20),(100,40)):
            load({"xacPreset":"jade","timeline-opacity":opacity,"timeline-blur":blur})
            actual = value("#timeline-sticky","background-color")
            alpha = page.locator("#timeline-sticky").evaluate("""e => {
                const c=document.createElement('canvas').getContext('2d');
                c.fillStyle=getComputedStyle(e).backgroundColor; c.fillRect(0,0,1,1);
                return c.getImageData(0,0,1,1).data[3]/255;
            }""")
            assert abs(alpha-opacity/100) < .005, (opacity,actual,alpha)
            assert value("#timeline-sticky","backdrop-filter") == f"blur({blur}px)"
            assert "/ 0.85)" in value("#sticky-glass","background-color")
            assert "/ 0.85)" in value("#settings-header","background-color")
            assert value("#timeline-tabs","background-color") == "rgba(0, 0, 0, 0)"
            assert value("#timeline-add","background-color") == "rgba(0, 0, 0, 0)"
            assert value("#post","background-color") == rgb(palettes["jade"]["colors"][1])
            assert value("#initial-chat-launcher","backdrop-filter") == "blur(12px)"
        override_selectors = {"bg":("html","background-color"),"surface":("#post","background-color"),
          "accent":("#button","background-color"),"text":("#primary","color"),"muted":("#muted","color"),
          "link":("#link","color"),"border":("#post","border-top-color"),"popup":("#popup","background-color"),
          "button-text":("#button","color")}
        for role,(selector,prop) in override_selectors.items():
            load({"xacPreset":"daylight","mode-"+role:"custom","color-"+role:"#123456"})
            assert value(selector,prop) == "rgb(18, 52, 86)", (role,selector,prop,value(selector,prop))
            if role == "accent":
                assert value("#posted-bubble","background-color") == "rgb(18, 52, 86)"
                assert value("#verification","fill") == "rgb(18, 52, 86)"
            if role == "button-text":
                assert value("#posted-arrow","fill") == "rgb(18, 52, 86)"
                assert value("#posted-label","color") == "rgb(18, 52, 86)"
            if role == "popup":
                assert value("#initial-chat-launcher","background-color") == "rgb(18, 52, 86)"
            if role == "text":
                assert value("#initial-chat-icon","fill") == "rgb(18, 52, 86)"
            if role == "border":
                assert value("#initial-chat-launcher","border-top-color") == "rgb(18, 52, 86)"
        load({"font-mode":"consolas","font-size-mode":"custom","font-size":19,"visibility-grok":"hide",
              "visibility-footer":"hide","wallpaper-mode":"on","wallpaper-image":'linear-gradient(red, blue)',
              "wallpaper-overlay":30,"wallpaper-blur":5,"panel-opacity":85})
        assert "Consolas" in value("#bodytext","font-family")
        assert value("#bodytext","font-size") == "19px"
        assert value("#grok","display") == "none"
        assert value("#footer","display") == "none"
        assert "linear-gradient" in page.locator("html").evaluate("(e)=>getComputedStyle(e,'::before').backgroundImage")
        assert page.locator("html").evaluate("(e)=>getComputedStyle(e,'::before').filter") == "blur(5px)"
        assert page.locator("html").evaluate("(e)=>getComputedStyle(e,'::before').opacity") == "0.7"
        # Check each new sidebar setting in isolation, including matching
        # alternate routes, and prove that in-content links are unaffected.
        sidebar_items = {
          "home": '<a href="/home" data-testid="AppTabBar_Home_Link">Home</a>',
          "explore": '<a href="/explore">Explore</a>',
          "notifications": '<a data-testid="SideNav_Notifications_Link">Notifications</a>',
          "chat": '<a href="/i/chat">Chat</a><a href="/messages">Messages</a>',
          "calls": '<a href="/i/calls">Calls</a>',
          "grok": '<a href="/i/grok">Grok</a>',
          "history": '<a href="/i/history">History</a><a href="/i/bookmarks">Bookmarks</a>',
          "creator": '<a href="/i/jf/creators/studio">Creator Studio</a>',
          "articles": '<a href="/compose/articles">Articles</a>',
          "premium": '<a href="/i/premium_sign_up">Premium</a>',
          "communities": '<a href="/i/communities">Communities</a>',
          "lists": '<a href="/example/lists">Lists</a>',
          "profile": '<a aria-label="Profile" href="/example">Profile</a>',
          "more": '<button data-testid="AppTabBar_More_Menu">More</button><button aria-haspopup="menu">More variant</button>',
        }
        def sidebar_load(params):
            nav_html = "".join(f'<div data-fixture="{key}">{markup}</div>' for key,markup in sidebar_items.items())
            # Direct child More variant is intentionally markup outside the
            # wrapper so the alternative selector uses the observed hierarchy.
            nav_html = nav_html.replace('<button aria-haspopup="menu">More variant</button>', '')
            page.set_content('<!doctype html><div id="react-root"><header role="banner">'
              '<h1 data-fixture="logo"><a href="/home">Logo</a></h1><nav role="navigation">'+nav_html+
              '<button id="more-direct" aria-haspopup="menu">More variant</button></nav>'
              '<div data-fixture="post"><a data-testid="SideNav_NewTweet_Button" href="/compose/post">Post</a></div>'
              '<div data-fixture="account"><button data-testid="SideNav_AccountSwitcher_Button">Account</button></div>'
              '</header><main><nav id="content-nav">'+
              ''.join(sidebar_items.values())+'</nav><a data-testid="SideNav_NewTweet_Button">Other post</a></main>'
              '<aside data-testid="sidebarColumn"><aside aria-label="Subscribe to Premium">Offer</aside>'
              '<nav data-fixture="footer" aria-label="Footer"><a href="/terms">Terms</a></nav></aside></div>')
            page.add_style_tag(content=unscoped_fixture_css(expand(params)))
        selectors = {k:f'[data-fixture="{k}"] > :is(a,button)' for k in sidebar_items}
        selectors.update({"logo":'[data-fixture="logo"] > a',
                          "post":'[data-fixture="post"] > a',
                          "account":'[data-fixture="account"] > button',
                          "footer":'[data-fixture="footer"]'})
        def assert_sidebar(hidden):
            for k,sel in selectors.items():
                states = page.locator(sel).evaluate_all("(nodes)=>nodes.map(n=>getComputedStyle(n).display==='none')")
                assert states and all(x == (k in hidden) for x in states), (k,hidden,states)
            assert (value("#more-direct","display")=="none") == ("more" in hidden)
            assert (value('[data-testid="sidebarColumn"] aside',"display")=="none") == ("right-promotions" in hidden)
            assert page.locator("#content-nav :is(a,button)").evaluate_all("(nodes)=>nodes.every(n=>getComputedStyle(n).display!=='none')")
            assert value('main > [data-testid="SideNav_NewTweet_Button"]',"display")!="none"
        sidebar_load({})
        assert_sidebar(set())
        for control in selectors:
            sidebar_load({"visibility-"+control:"hide"})
            assert_sidebar({control})
        sidebar_load({"visibility-"+k:"hide" for k in selectors})
        assert_sidebar(set(selectors))

        # Right rail fixture with the audited sticky search and card-shell
        # variants. Keep unrelated main content and search results intact.
        right_modules = {
            "right-search": '<div id="right-search" class="r-1h3ijdo r-1h8ys4a r-kemksi" style="background:black;border:1px solid black;box-shadow:0 0 2px black"><form role="search"><div><div id="right-pill" class="r-kemksi r-1roi411 r-sdzlij r-1777fci" style="border:1px solid black"><div class="r-42olwf"><input id="right-query" data-testid="SearchBox_Search_Input" role="combobox"></div></div></div><div role="listbox" id="right-results">Suggestions</div></form></div>',
            "right-promotions": '<aside id="right-promotions" class="r-1wioyrx">Offer</aside>',
            "right-news": '<div id="right-news" class="r-1ifxtd0 r-1phboty"><h2>News</h2><div class="r-13awgt0"><div class="r-6koalj r-eqz5dr"><div role="link" data-testid="fixture-news-link">Example</div></div></div></div>',
            "right-trends": '<div id="right-trends" class="r-1ifxtd0 r-1phboty"><section role="region"><h2>Trends</h2><div data-testid="trend">Example</div><a href="/explore">More</a></section></div>',
            "right-live": '<div id="right-live" class="r-1ifxtd0 r-1phboty"><h2>Live</h2><div data-testid="placementTracking"><button class="r-1mmae3n r-eqz5dr">Example</button></div></div>',
            "right-people": '<div id="right-people" class="r-1ifxtd0 r-1phboty"><aside><h2>People</h2><div data-testid="UserCell">Example</div></aside></div>',
            "footer": '<div id="right-footer" class="r-1ifxtd0 r-1yadl64"><nav class="r-1w6e6rj r-3pj75a">Footer</nav></div>',
        }
        def right_load(params):
            page.set_content('<!doctype html><style>.r-kemksi{background:black}</style><div id="react-root"><header role="banner"><nav><a id="left-premium" href="/i/premium_sign_up">Premium</a></nav></header><main><div data-testid="primaryColumn"><article id="right-feed">Feed</article><form role="search"><div class="r-1roi411" id="main-search"><input data-testid="SearchBox_Search_Input"></div></form></div><div id="right-rail" data-testid="sidebarColumn">'+''.join(right_modules.values())+'<div id="unknown-card">Other module</div></div></main></div>')
            page.add_style_tag(content=unscoped_fixture_css(expand(params)))
        def check_right(hidden):
            for key in right_modules:
                sel="#right-footer" if key=="footer" else "#"+key
                assert (value(sel,"display")=="none") == (key in hidden), (key,hidden)
            assert value("#right-feed","display")!="none"
            assert value("#main-search","display")!="none"
            assert value("#left-premium","display")!="none"
            assert value("#unknown-card","display")!="none"
        right_load({})
        check_right(set())
        for control in right_modules:
            right_load({"visibility-"+control:"hide"})
            check_right({control})
        right_load({"visibility-"+k:"hide" for k in right_modules})
        check_right(set(right_modules))
        right_load({"visibility-right-all":"hide"})
        assert value("#right-rail","display")=="none"
        assert value("#right-feed","display")!="none"
        assert value("#left-premium","display")!="none"
        right_load({"visibility-premium":"hide"})
        assert value("#left-premium","display")=="none"
        assert value("#right-promotions","display")!="none"
        for key in palettes:
            right_load({"xacPreset":key,"timeline-opacity":40,"timeline-blur":18})
            assert value("#right-search","background-color")=="rgba(0, 0, 0, 0)", key
            assert value("#right-search","box-shadow")=="none", key
            assert value("#right-search","backdrop-filter")=="none", key
            rgba=page.locator("#right-pill").evaluate("""e => {
                const c=document.createElement('canvas').getContext('2d');
                c.fillStyle=getComputedStyle(e).backgroundColor; c.fillRect(0,0,1,1);
                return c.getImageData(0,0,1,1).data[3]/255;
            }""")
            assert abs(rgba-.4)<.005, (key,value("#right-pill","background-color"),rgba)
            assert value("#right-pill","backdrop-filter")=="blur(18px)", key
            assert value("#right-pill","border-top-left-radius")=="9999px", key
            assert value("#right-results","background-color")==rgb(palettes[key]["colors"][1]), key
            assert value("#main-search","backdrop-filter")=="none", key
            page.locator("#right-query").focus()
            assert value("#right-pill","border-top-color")==rgb(palettes[key]["colors"][2]), key

        # Test that Off restores both a native graphic and a native shadow,
        # rather than forcing flat values on all existing presets.
        for params in ({"xacPreset":"arctic"},{"xacPreset":"cyber-butterfly","glass-mode":"off"}):
            load(params)
            page.add_style_tag(content='#post{background-image:linear-gradient(red,blue)!important} #button{box-shadow:0 0 2px red!important}')
            assert "gradient(" in value("#post","background-image"), params
            assert "rgb(255, 0, 0)" in value("#button","box-shadow"), params
            assert value("html","background-image")=="none", params
            assert value("#compose","background-image")=="none",params
        load({"xacPreset":"cyber-butterfly","glass-mode":"on","timeline-opacity":40,"timeline-blur":18})
        assert value("#timeline-sticky","backdrop-filter")=="blur(18px)"
        assert "gradient(" in value("#timeline-sticky","background-image")

        # Standalone CSS reaches inherited tokens, but cannot override locally
        # reset tokens inside a shadow root (the real X Chat/Calls audit).
        load({"xacPreset":"magenta"})
        page.evaluate("""() => {
          const shadow = document.querySelector('#shadow-host').attachShadow({mode:'open'});
          shadow.innerHTML = '<style>.inherited{background:var(--x-bg-primary);color:var(--x-fg-primary)}.native{--x-bg-primary:#000;--x-fg-primary:#fff;--x-fg-warning:#f80;background:var(--x-bg-primary);color:var(--x-fg-primary)}.warning{color:var(--x-fg-warning)}.primitive{--x-bg-primary:var(--x-black);--x-fg-primary:var(--x-white);--x-bg-inputs:var(--x-neutral-900);background:var(--x-bg-primary);color:var(--x-fg-primary)}.primitive-input{background:var(--x-bg-inputs);color:var(--x-neutral-400)}</style><div class="inherited">Inherited</div><div class="primitive">Primitive alias<div class="primitive-input">Input</div></div><div class="native">Locally reset<span class="warning">Warning</span></div>';
          const foreign=document.querySelector('#foreign-host').attachShadow({mode:'open'});
          foreign.innerHTML='<div style="background:black">Foreign</div>';
        }""")
        assert value("#shadow-host .inherited","background-color") == rgb(palettes["magenta"]["colors"][0])
        assert value("#shadow-host .inherited","color") == rgb(palettes["magenta"]["colors"][3])
        assert value("#shadow-host .primitive","background-color") == rgb(palettes["magenta"]["colors"][0])
        assert value("#shadow-host .primitive","color") == rgb(palettes["magenta"]["colors"][3])
        assert value("#shadow-host .primitive-input","background-color") == rgb(palettes["magenta"]["colors"][1])
        assert value("#shadow-host .primitive-input","color") == rgb(palettes["magenta"]["colors"][4])
        assert value("#shadow-host .native","background-color") == "rgb(0, 0, 0)"
        assert value("#shadow-host .native","color") == "rgb(255, 255, 255)"
        assert value("#shadow-host .warning","color") == "rgb(255, 136, 0)"
        assert value("#foreign-host div","background-color") == "rgb(0, 0, 0)"
        page.evaluate("""() => document.documentElement.style.setProperty('--xac-bg','#123456')""")
        assert value("#shadow-host .inherited","background-color") == "rgb(18, 52, 86)"
        assert value("#shadow-host .primitive","background-color") == "rgb(18, 52, 86)"
        assert value("#shadow-host .native","background-color") == "rgb(0, 0, 0)"
        page.evaluate("""() => {
          document.documentElement.style.setProperty('--xac-text','#375789');
          document.documentElement.style.setProperty('--xac-muted','#987654');
        }""")
        assert value("#shadow-host .primitive","color") == "rgb(55, 87, 137)"
        assert value("#shadow-host .primitive-input","color") == "rgb(152, 118, 84)"
        # Chat's audited empty-state bubble consumes hsl(var(--color-gray-0)).
        # Model both reachable host inheritance and an internal reset; the
        # latter reproduces the observed no-change result. No theme workaround
        # is injected across the shadow root, and the media colors stay intact.
        page.evaluate("""() => {
          const root=document.querySelector('#shadow-host').shadowRoot;
          const style=document.createElement('style');
          style.textContent='.bubble{background-color:hsl(var(--color-gray-0))}.local-gray{--color-gray-0:223 14% 10%}';
          root.append(style);
          for(const [id,cls] of [['reachable-gray','bubble'],['local-gray','bubble local-gray']]){
            const e=document.createElement('div');e.id=id;e.className=cls;root.append(e);
          }
          document.querySelector('#shadow-host').style.setProperty('--color-gray-0','210 35% 20%');
        }""")
        bubble_before=value("#local-gray","background-color")
        reachable_before=value("#reachable-gray","background-color")
        # A plain rgb() variable probe is not appropriate for hsl(var(...)).
        # Use a valid HSL channel tuple instead, and assert the two cases.
        page.add_style_tag(content=':root, body, body :where(*) {--color-gray-0:120 100% 25% !important}')
        assert value("#reachable-gray","background-color")=="rgb(0, 128, 0)"
        assert value("#reachable-gray","background-color")!=reachable_before
        assert value("#local-gray","background-color")==bubble_before
        assert value("#foreign-host div","background-color")=="rgb(0, 0, 0)"
        page.set_viewport_size({"width":360,"height":700})
        assert page.locator("#post").is_visible()
        browser.close()
        print("PASS: Standalone CSS: 13 palettes, 9 independent overrides, focused search, navigation, embedded light DOM, semantic colors, 25 independent visibility controls, inherited primitive aliases and literal shadow boundary in synthetic browser fixture (" + engine + ")")


if __name__ == "__main__":
    test()

