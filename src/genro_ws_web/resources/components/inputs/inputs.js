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
// Each widget only declares its input `type` (the cross-runtime contract
// is the tag name, CMP.1). New text-like inputs are a two-line subclass.

class GnrInput extends HTMLElement {
  static get observedAttributes() { return ["value", "placeholder"]; }

  get inputType() { return "text"; }   // subclasses override this

  _configure(_input) {}                // subclasses tweak the inner input

  constructor() {
    super();
    var root = this.attachShadow({ mode: "open" });
    var style = document.createElement("style");
    style.textContent =
      ":host { display: inline-block; }" +
      "input { width: 100%; box-sizing: border-box; font: inherit; }";
    root.appendChild(style);
    this._input = document.createElement("input");
    this._input.type = this.inputType;
    this._configure(this._input);
    root.appendChild(this._input);
  }

  connectedCallback() {
    if (this.hasAttribute("value")) {
      this._input.value = this.getAttribute("value");
    }
    if (this.hasAttribute("placeholder")) {
      this._input.placeholder = this.getAttribute("placeholder");
    }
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
    }
  }

  get value() { return this._input.value; }
  set value(v) { this._input.value = v; }
}

class GnrTextbox extends GnrInput { get inputType() { return "text"; } }
class GnrPasswordbox extends GnrInput { get inputType() { return "password"; } }
class GnrDatepicker extends GnrInput { get inputType() { return "date"; } }
class GnrTimepicker extends GnrInput { get inputType() { return "time"; } }
class GnrNumberbox extends GnrInput { get inputType() { return "number"; } }
class GnrSlider extends GnrInput { get inputType() { return "range"; } }

customElements.define("gnr-textbox", GnrTextbox);
customElements.define("gnr-passwordbox", GnrPasswordbox);
customElements.define("gnr-datepicker", GnrDatepicker);
customElements.define("gnr-timepicker", GnrTimepicker);
customElements.define("gnr-numberbox", GnrNumberbox);
customElements.define("gnr-slider", GnrSlider);
