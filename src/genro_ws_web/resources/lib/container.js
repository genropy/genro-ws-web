/* Copyright 2025 Softwell S.r.l. - SPDX-License-Identifier: Apache-2.0 */
// container.js — client behaviour for the layout containers.
//
// The kernel (genro.js) stays container-agnostic: after every render it
// announces a DOM change with the `gnr:dom-updated` event, and this
// module re-wires the containers. Both binders are IDEMPOTENT (a marker
// on the element / an overwrite of one handler), so re-running on every
// update is safe — a re-rendered container simply re-wires.
//
// - splitter: the draggable resize bar on a regioned borderContainer
//   child (the `splitter` attribute). The dragged size is client UI
//   state (an inline style), like the <details> open state.
// - grid sync: a three-box grid's header/footer mirror the data body's
//   horizontal scroll (separate scrollers cannot be coupled in CSS).

(function () {
  function mainWindow() {
    return document.getElementById("mainWindow");
  }

  // Plant a drag bar on the region's inner edge. Flush with the edge
  // (`edge: 0`): the region carries overflow:auto, which would clip — and
  // make ungrabbable — a bar sticking out past the edge.
  function bindSplitters() {
    var main = mainWindow();
    if (!main) return;
    var edges = { left: "right", right: "left", top: "bottom", bottom: "top" };
    main.querySelectorAll(
      ".gnr-bordercontainer > [region][splitter]"
    ).forEach(function (region) {
      if (region._gnrSplitter) return;
      region._gnrSplitter = true;
      var side = region.getAttribute("region");
      var edge = edges[side];
      if (!edge) return;                        // center never splits
      var horizontal = side === "left" || side === "right";
      region.style.position = "relative";
      var bar = document.createElement("div");
      bar.className = "gnr-splitter";
      bar.style[edge] = "0";
      bar.style.cursor = horizontal ? "col-resize" : "row-resize";
      if (horizontal) {
        bar.style.top = "0"; bar.style.bottom = "0";
        bar.style.width = "6px";
      } else {
        bar.style.left = "0"; bar.style.right = "0";
        bar.style.height = "6px";
      }
      region.appendChild(bar);
      bar.addEventListener("pointerdown", function (e) {
        e.preventDefault();
        bar.setPointerCapture(e.pointerId);
        var move = function (ev) {
          var r = region.getBoundingClientRect();
          if (side === "left") {
            region.style.width = Math.max(40, ev.clientX - r.left) + "px";
          } else if (side === "right") {
            region.style.width = Math.max(40, r.right - ev.clientX) + "px";
          } else if (side === "top") {
            region.style.height = Math.max(40, ev.clientY - r.top) + "px";
          } else {
            region.style.height = Math.max(40, r.bottom - ev.clientY) + "px";
          }
        };
        var up = function () {
          bar.removeEventListener("pointermove", move);
          bar.removeEventListener("pointerup", up);
        };
        bar.addEventListener("pointermove", move);
        bar.addEventListener("pointerup", up);
      });
    });
  }

  function bindGridSync() {
    document.querySelectorAll(".gnr-grid-body").forEach(function (body) {
      body.onscroll = function () {
        body.parentElement
          .querySelectorAll(":scope > .gnr-grid-edge")
          .forEach(function (row) { row.scrollLeft = body.scrollLeft; });
      };
    });
  }

  document.addEventListener("gnr:dom-updated", function () {
    bindSplitters();
    bindGridSync();
  });
})();
