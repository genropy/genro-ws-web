/* Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0 */
// Input widgets as web components — one shared base, the family on top.
//
// GnrInput is the common machinery: a shadow-DOM <input> that speaks the
// NATIVE input contract (a `value` property and composed bubbling `input`
// events). Shadow retargeting makes the HOST the event target, so the
// kernel's delegated listener sees one element carrying the id and the
// value — the wire stays {id, value}. A value patch on a non-input does
// setAttribute, and `observedAttributes` forwards it to the inner input;
// `placeholder` (the ghost) rides the same way. The focused inner input
// is sovereign: a server value never overwrites what the user is typing.
//
// STRUCTURE (the legacy labledBox refounded):
//   .labledBox[.labledBox_<side>]
//     .labledBox_label   ← the EXTERNAL label (lbl), positioned by side
//     .labledBox_content  ← the field(s); subclasses fill it
//
// LABEL — lbl + side + lbl_*: the widget builds its own external label
// in `side` direction (top/left/right/bottom); `side` is explicit, else
// inherited from the nearest `data-label-side` ancestor (formlet → page
// → app) via closest, else "left". `lbl_*` attributes become inline
// styles on the label.
//
// THEMING — the shadow is a bubble: external CSS classes don't enter, so
// styling is BY CONTRACT. Colours/sizes come from CSS custom properties
// (they DO cross the bubble) named after the legacy theme (--field-*,
// --gnrfieldlabel-color, ...), each with a fallback so it works unthemed;
// the `label`/`field` parts are exposed via `::part` for per-page tweaks.

class GnrInput extends HTMLElement {
  static get observedAttributes() {
    return ["value", "placeholder", "lbl", "side", "disabled", "readonly"];
  }

  get inputType() { return "text"; }   // subclasses override this

  _configure(_input) {}                // subclasses tweak the inner input

  // subclasses fill the content box (the base puts just the input)
  _buildContent(content) { content.appendChild(this._input); }

  constructor() {
    super();
    var root = this.attachShadow({ mode: "open" });
    var style = document.createElement("style");
    style.textContent = GnrInput.CSS;
    root.appendChild(style);

    this._box = document.createElement("div");
    this._box.className = "labledBox labledBox_left";

    this._label = document.createElement("label");
    this._label.className = "labledBox_label";
    this._label.setAttribute("part", "label");
    this._label.htmlFor = "f";

    this._content = document.createElement("div");
    this._content.className = "labledBox_content";

    this._input = document.createElement("input");
    this._input.id = "f";
    this._input.type = this.inputType;
    this._input.setAttribute("part", "field");
    this._configure(this._input);
    this._buildContent(this._content);

    this._box.appendChild(this._label);
    this._box.appendChild(this._content);
    root.appendChild(this._box);
  }

  connectedCallback() {
    if (this.hasAttribute("value")) {
      this._input.value = this.getAttribute("value");
    }
    if (this.hasAttribute("placeholder")) {
      this._input.placeholder = this.getAttribute("placeholder");
    }
    this._applyLbl();
    this._applySide();
    this._applyLblStyles();
    this._input.disabled = this.hasAttribute("disabled");
    this._input.readOnly = this.hasAttribute("readonly");
  }

  attributeChangedCallback(name, _old, fresh) {
    if (name === "value") {
      var focused = this.shadowRoot
        && this.shadowRoot.activeElement === this._input;
      if (!focused && this._input.value !== fresh) {
        this._input.value = fresh == null ? "" : fresh;
      }
    } else if (name === "placeholder") {
      this._input.placeholder = fresh == null ? "" : fresh;
    } else if (name === "lbl") {
      this._applyLbl();
    } else if (name === "side") {
      this._applySide();
    } else if (name === "disabled") {
      this._input.disabled = fresh !== null;
    } else if (name === "readonly") {
      this._input.readOnly = fresh !== null;
    }
  }

  _applyLbl() {
    this._label.textContent = this.getAttribute("lbl") || "";
  }

  // `side` wins if set on the field; otherwise inherit the nearest
  // ancestor's data-label-side (formlet → page → app); otherwise "left".
  _applySide() {
    var side = this.getAttribute("side");
    if (!side) {
      var anc = this.closest("[data-label-side]");
      side = anc ? anc.getAttribute("data-label-side") : "left";
    }
    this._box.className = "labledBox labledBox_" + side;
  }

  // lbl_* / lbl-* attributes -> inline styles on the label
  // (lbl_color -> color, lbl_font_weight -> font-weight).
  _applyLblStyles() {
    var label = this._label;
    Array.from(this.attributes).forEach(function (attr) {
      var n = attr.name;
      if (n !== "lbl" && (n.indexOf("lbl_") === 0 || n.indexOf("lbl-") === 0)) {
        label.style.setProperty(n.slice(4).replace(/_/g, "-"), attr.value);
      }
    });
  }

  get value() { return this._input.value; }
  set value(v) { this._input.value = v; }
}

// Theming by contract: CSS custom properties named after the legacy
// theme, each with a fallback so the widget works untouched.
GnrInput.CSS =
  ":host { display: inline-block; }" +
  ".labledBox { display: flex; gap: 4px; }" +
  ".labledBox_left { flex-direction: row; align-items: center; }" +
  ".labledBox_right { flex-direction: row-reverse; align-items: center; }" +
  ".labledBox_top { flex-direction: column; align-items: stretch; }" +
  ".labledBox_bottom { flex-direction: column-reverse; align-items: stretch; }" +
  ".labledBox_label {" +
  "  color: var(--gnrfieldlabel-color, #555);" +
  "  font-size: var(--form-label-font-size, 0.85em);" +
  "  font-weight: var(--formlet-label-font-weight, 600);" +
  "  white-space: nowrap;" +
  "}" +
  ".labledBox_label:empty { display: none; }" +
  ".labledBox_content { flex: 1; min-width: 0; }" +
  "input { font: inherit; box-sizing: border-box; width: 100%;" +
  "  background: var(--field-bg, #fff);" +
  "  border: 1px solid var(--field-border, #c8c8c8);" +
  "  border-radius: var(--form-field-radius, 3px); padding: 2px 5px; }" +
  "input:focus { outline: none; border-color: var(--field-focus-border, #4a90d9); }" +
  "input[readonly] { background: var(--field-readonly-bg, #f5f5f5);" +
  "  border-color: var(--field-readonly-border, #d8d8d8); }" +
  "input:disabled { background: var(--field-disabled-bg, #eee);" +
  "  border-color: var(--field-disabled-border, #ddd); cursor: not-allowed; }" +
  // checkbox: the box keeps its native size, the caption sits beside it
  ".gnr-checkbox-content { display: flex; align-items: center; gap: 6px; }" +
  ".gnr-checkbox-content input { width: auto; flex: none; }" +
  ".gnr-checkbox-caption { font: inherit; }";

class GnrTextBox extends GnrInput { get inputType() { return "text"; } }
class GnrPasswordbox extends GnrInput { get inputType() { return "password"; } }
class GnrNumberTextBox extends GnrInput { get inputType() { return "number"; } }
class GnrDateTextBox extends GnrInput { get inputType() { return "date"; } }
class GnrTimeTextBox extends GnrInput { get inputType() { return "time"; } }
class GnrHorizontalSlider extends GnrInput { get inputType() { return "range"; } }

// Checkbox — the special citizen: state is `checked` (a boolean), not
// `value`. It keeps the external label (lbl + side, inherited from
// GnrInput) AND adds its own inner <label> (html_label) beside the box.
// `get type() === "checkbox"` routes the kernel to read `el.checked`;
// `value` is inherited so the kernel still recognises it as a widget.
class GnrCheckbox extends GnrInput {
  static get observedAttributes() {
    // `html_label` (the inner caption) reaches the tag de-prefixed as
    // `label` (the render strips the html_ escape).
    return ["checked", "lbl", "side", "disabled", "label"];
  }

  get inputType() { return "checkbox"; }
  get type() { return "checkbox"; }     // kernel onInput -> el.checked

  _buildContent(content) {
    content.classList.add("gnr-checkbox-content");
    content.appendChild(this._input);
    this._caption = document.createElement("label");
    this._caption.htmlFor = "f";
    this._caption.className = "gnr-checkbox-caption";
    this._caption.setAttribute("part", "caption");
    content.appendChild(this._caption);
  }

  connectedCallback() {
    this._applyLbl();
    this._applySide();
    this._applyLblStyles();
    this._input.disabled = this.hasAttribute("disabled");
    this._input.checked = GnrCheckbox.truthy(this.getAttribute("checked"));
    this._caption.textContent = this.getAttribute("label") || "";
  }

  attributeChangedCallback(name, _old, fresh) {
    if (name === "checked") {
      var focused = this.shadowRoot
        && this.shadowRoot.activeElement === this._input;
      if (!focused) this._input.checked = GnrCheckbox.truthy(fresh);
    } else if (name === "label") {
      if (this._caption) this._caption.textContent = fresh || "";
    } else {
      super.attributeChangedCallback(name, _old, fresh);
    }
  }

  // A boolean attribute: present (even empty) is true; only an explicit
  // falsy string flips it off; absent is false.
  static truthy(v) {
    return v != null && v !== "false" && v !== "False"
      && v !== "0" && v !== "None";
  }

  get checked() { return this._input.checked; }
  set checked(v) { this._input.checked = !!v; }
}

customElements.define("gnr-textbox", GnrTextBox);
customElements.define("gnr-passwordbox", GnrPasswordbox);
customElements.define("gnr-numbertextbox", GnrNumberTextBox);
customElements.define("gnr-datetextbox", GnrDateTextBox);
customElements.define("gnr-timetextbox", GnrTimeTextBox);
customElements.define("gnr-horizontalslider", GnrHorizontalSlider);
customElements.define("gnr-checkbox", GnrCheckbox);
