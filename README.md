<p align="center">
  <img src="assets/readme/banner.webp" width="100%" alt="The overview of the gallery. A highlight glides along a list of files, a day is picked in a calendar, a switch and a slider move, then the theme turns dark.">
</p>

<p align="center">
  <a href="https://www.fluidfunctionalism.com"><b>Fluid Functionalism</b></a> for native apps, written in <a href="https://github.com/anomalyco/blood">Blood</a> and drawn on the GPU by <a href="https://ui.zrow.dev">zrowui</a>.<br>
  59 components with a hover that glides, springs that settle, and nothing that jumps.
</p>

<p align="center">
  <a href="https://ui.zrow.dev/fluid/"><b>Try all of them in the browser</b></a> &nbsp;·&nbsp;
  <a href="#get-started"><b>Get started</b></a> &nbsp;·&nbsp;
  <a href="#components"><b>Components</b></a> &nbsp;·&nbsp;
  <a href="API.md"><b>API</b></a> &nbsp;·&nbsp;
  <a href="https://ui.zrow.dev/docs/"><b>Docs of zrowui</b></a>
</p>

> **The design is by [Micka Touillaud](https://github.com/mickadesign/fluid-functionalism).** Fluid Functionalism is a registry of React components for the web: see [its site](https://www.fluidfunctionalism.com) and [its source](https://github.com/mickadesign/fluid-functionalism). This is an independent port to Blood. Its author did not make or approve it.

## Get started

You need Blood 0.0.29 in `PATH`. In the `app` folder of a project made with `zrowui new`:

```sh
blood pkg add github:StringNick/zrowui-fluidkit@latest --name zrowui_fluidkit --path pkg/fluidkit --caps Clock,Env,Fs,Scheduler,Stdio --allow-ffi
blood pkg lock
```

`latest` is the newest release, built with the newest zrowui. `package.lock` keeps your commit until you run `blood pkg update`.

Blood wants one name for one package, so your app has to say `latest` for `zrowui_ui` too, as an app made with `zrowui new` does. `main` follows `zrowui@v0.5.0` / Blood `0.0.29`. If yours names a version, take the pair that belongs together: `zrowui-fluidkit@v0.2.0` goes with `zrowui@v0.5.0`, and `v0.1.0` goes with `v0.3.0`.

The kit is set in Inter. Copy [`fonts/inter`](fonts/inter) into your app and name the folder in `with_ui_font_in`, as below.

## A whole app

This is [`app/quickstart`](app/quickstart/main.blood) without its test. A component is a function: it takes the kit, what to show, and the message to send.

```blood
namespace fluid_quickstart

struct State {
    name: str = ""
    shared: bool = false
    created: Option<str> = .None
}

@derive(Copy, Eq)
enum Msg { Name, Share, Create, Reset }

fn update(mut s: State, move msg: Msg, move ev: zrowui_ui.UiEvent) -> bool {
    match msg {
        .Name => s.name = ev.value.clone()
        .Share => s.shared = !s.shared
        .Create => if !s.name.trim().is_empty() { s.created = .Some(s.name.trim()) }
        .Reset => s = State {}
    }
    true
}

fn view(s: State) -> zrowui_ui.View<Msg> {
    let k = zrowui_fluidkit.Kit.light()
    let rows: Vec<zrowui_ui.View<Msg>> = []
    if s.created is .Some(name) {
        let status = if s.shared { "Shared with the team" } else { "Private" }
        rows.push(zrowui_fluidkit.text<Msg>(k, name, .Title, k.theme.foreground))
        rows.push(zrowui_fluidkit.text<Msg>(k, status, .Body, k.theme.muted_foreground))
        rows.push(zrowui_fluidkit.button<Msg>(k, zrowui_fluidkit.ButtonProps.new("New project"), .Reset).with_test_id("reset"))
    } else {
        let name = zrowui_fluidkit.InputProps.new("name", s.name, "Project name").with_placeholder("Field recordings")
        let submit = zrowui_fluidkit.ButtonProps.new("Create project").with_disabled(s.name.trim().is_empty())
        rows.push(zrowui_fluidkit.text<Msg>(k, "New project", .Title, k.theme.foreground))
        rows.push(zrowui_fluidkit.field<Msg>(k, zrowui_fluidkit.FieldProps.new("Project name"), zrowui_fluidkit.input<Msg>(k, name, .Name)))
        rows.push(zrowui_fluidkit.switch<Msg>(k, zrowui_fluidkit.SwitchProps.new("Share with the team", s.shared), .Share).with_test_id("share"))
        rows.push(zrowui_fluidkit.button<Msg>(k, submit, .Create).with_test_id("create"))
    }
    zrowui_fluidkit.kit_root<Msg>(k, move rows).merge_style(zrowui_ui.Style.new().padding(24.0f32).gap(16.0f32))
}

fn window() -> zrowui_ui.AppConfig {
    zrowui_ui.AppConfig.default_with("Projects", 420u32, 280u32).with_ui_font_in("Inter", ["fonts/inter"])
}

pub fn main() -> u8 {
    provide { zrowui_ui.Native, std.sys.Host } {
        let result = zrowui_ui.run_events<State, Msg>(window(), State {}, view, update)
        if result == 0i32 { 0u8 } else { 1u8 }
    }
}
```

```sh
blood run app/quickstart
```

`Kit` holds the theme, the density, the corners and the zoom. It is a value, so one part of a window can have another one:

```blood
let k = zrowui_fluidkit.Kit.dark().with_size(.Compact).with_shape(.Pill).with_scale(1.25f32)
```

## What is in it

<table>
  <tr>
    <td width="50%" valign="top"><img src="assets/readme/hover.webp" width="100%" alt="One highlight follows the pointer down a list, and selected neighbours join into one block."><br><b>One highlight that follows you</b><br>It glides from row to row. Selected neighbours join, and split again.</td>
    <td width="50%" valign="top"><img src="assets/readme/controls.webp" width="100%" alt="Checkboxes merge, a switch is flipped, sliders are dragged."><br><b>Controls with springs</b><br>Checkboxes, switches, and sliders with stops, ranges and a bubble.</td>
  </tr>
  <tr>
    <td valign="top"><img src="assets/readme/menus.webp" width="100%" alt="A menu opens, the pointer cuts across to its submenu, then a dialog asks a question."><br><b>Menus you can cut across</b><br>The way to a submenu may be diagonal. Dialogs and drawers give the focus back.</td>
    <td valign="top"><img src="assets/readme/data.webp" width="100%" alt="A range of days is chosen over two months, a colour is picked in a square, rows are selected in a table."><br><b>Dates, colours, tables</b><br>Ranges over two months, four colour formats, 10,000 rows with editors.</td>
  </tr>
  <tr>
    <td valign="top"><img src="assets/readme/chat.webp" width="100%" alt="An answer is written into a chat while the next message waits in a queue."><br><b>Everything for a conversation</b><br>Answers that stream, a queue, questions, steps, and code in colour.</td>
    <td valign="top"><img src="assets/readme/themes.webp" width="100%" alt="The same buttons in the light and the dark theme, compact, and with round and sharp corners."><br><b>One kit for all of it</b><br>Light and dark, two densities, three kinds of corners, zoom from 80 to 150 %.</td>
  </tr>
</table>

## Components

| | |
|---|---|
| **Actions** | Buttons, icon buttons, toolbars, badges, chips, key caps, cards, breadcrumbs, tabs, segmented controls, accordion |
| **Feedback** | Banners, toasts, confirmation, tooltips, skeletons |
| **Inputs** | Text field, text area, password field, input group, copy field, number field, file field, checkboxes, radio buttons, choice cards, switches, sliders, select, combobox, autocomplete, calendar, date picker, color picker |
| **Overlays** | Dropdown menu, context menu, command menu, navigation menu, popover, dialogs, drawer |
| **Data** | Table, data table |
| **Workspace** | Sidebar, workbench panes, board, lists, status bar, table of contents, empty state, settings rows |
| **Conversation** | Messages, composer, message queue, questions, thinking steps, code block, file thumbnails, notes in Markdown |
| **Foundations** | Fluid hover, springs, reveals, scroll areas, eight surface levels, six text roles, Lucide icons in two weights |

[API.md](API.md) links every function to its source and to its use in the gallery.

## What the web version has and this one does not

This is a port, not a mirror. What is missing or works differently:

- **Color picker**: no eyedropper.
- **Command menu**: no tabs, filters or suggestions.
- **Fields**: a number field always holds a number, and the value of a slider cannot be typed by clicking it.
- **Tooltips**: no key caps in them, and in a group the bubble does not glide from one control to the next.
- **Data table**: no bar over the selected rows, no context menu on a row, no undo and no selection of a block of cells.
- **Calendar**: days have no time zone.
- **Chat**: a sent message does not move to the top of the view, the composer has no suggestions and no history on <kbd>↑</kbd>, files cannot be dropped from the desktop, and a preview shows the kind of a file, not its content.
- **Sidebar**: no actions that appear on hover of a row.
- **Look**: surfaces are solid where the web version blurs what is behind them, and Inter is drawn at one optical size.

Tested without a window and in Chromium. Safari, Firefox, phones and screen readers are not tested yet.

## The gallery

```sh
blood run app/gallery
```

<kbd>⌘K</kbd> or <kbd>Ctrl</kbd>+<kbd>K</kbd> searches it. The same views run in the browser at [ui.zrow.dev/fluid](https://ui.zrow.dev/fluid/).

It can also check itself without a window. The first command goes through all pages and looks for text that cannot be read or is cut, controls without a name and things that overlap. The second makes pictures of them.

```sh
blood build app/gallery -o target/gallery
target/gallery --look target/look
target/gallery --dark --phone --shots target/shots
```

## What is where

| | |
|---|---|
| `pkg/fluidkit` | The components, `zrowui_fluidkit` |
| `pkg/gallery` | The pages of the gallery, shared by the window and the browser |
| `app/quickstart` | The smallest app |
| `app/gallery` | The gallery in a window |
| `app/web` | The gallery for the browser |
| `app/bench` | What a frame of it costs, with `zrowui_measure` |
| `app/film` | Plays the pages for the pictures above |

<details>
<summary><b>Work on it</b></summary>

<br>

The manifests name one version of zrowui, and Blood fetches it.

```sh
blood test pkg/fluidkit pkg/gallery app/gallery app/quickstart
python3 tools/api.py                  # after a change of a public function: API.md
python3 tools/catalog.py              # after a change of the pages: the routes and the search
tools/readme_media.sh                 # the pictures of this page
python3 tools/engine_version.py v0.3.0  # another version of zrowui in all manifests, then `blood pkg lock`
```

The gallery for the browser:

```sh
blood build app/web --target wasm32-unknown-unknown --emit cdylib --opt z -o target/zrowui_fluidkit.wasm
```

</details>

## Licence

[MIT](LICENSE), Copyright 2026 Nikita Orlov.

The design, the sizes, the colours, the motion and the behaviour come from [Fluid Functionalism](https://github.com/mickadesign/fluid-functionalism), Copyright 2026 Micka Touillaud, MIT as well: [its licence](licenses/FluidFunctionalism.txt). The icons are from [Lucide](https://lucide.dev), [ISC](licenses/Lucide.txt). Inter is under the [SIL Open Font License](fonts/inter/LICENSE.txt). [`NOTICE`](NOTICE) says what is where.
