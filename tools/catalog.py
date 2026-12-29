#!/usr/bin/env python3
"""Build the gallery routes and search index. Each row lists the components to find on that page."""
from pathlib import Path

groups = ['Overview', 'Foundations', 'Actions', 'Inputs', 'Overlays', 'Data', 'Workspace', 'Conversation']

# Pages whose sections are kept one by one. They take the state as `mut`.
parts = {'overview', 'hover', 'motion', 'reveal', 'typography', 'sizes', 'surfaces', 'icons', 'data'}

# key, group, title, glyph, component names, one line under the title
pages = [
    ('overview', 'Overview', 'Overview', 'LayoutGrid', 'Home Showcase Bento', 'Interface components with a hover that glides, springs that settle, and nothing that jumps.'),
    ('hover', 'Foundations', 'Fluid hover', 'Eye', 'FluidList FluidHoverHighlight SelectionFills', 'One highlight glides from item to item instead of blinking between them.'),
    ('motion', 'Foundations', 'Motion', 'Zap', 'Spring Tween Enter Exit', 'Three speeds cover every movement. The larger the thing that moves, the slower its spring.'),
    ('reveal', 'Foundations', 'Reveal & scroll', 'Sparkles', 'Skeleton RevealSwap ScrollArea Scrollbars', 'Content that arrives in order, holds its place while it loads, and fades at the edges.'),
    ('typography', 'Foundations', 'Typography', 'BookOpen', 'Text WeightLabel Notes Inline Callout', 'Six roles in Inter, and weights that change without moving a letter.'),
    ('sizes', 'Foundations', 'Sizes & shapes', 'Square', 'Density Zoom Radius', 'Two densities and three corner styles that hold across every component.'),
    ('surfaces', 'Foundations', 'Surfaces', 'Layers', 'Elevated Shadow Theme Colors', 'Eight levels of elevation, each a background paired with a shadow.'),
    ('icons', 'Foundations', 'Icons', 'Star', 'IconSwap Lucide', 'Lucide glyphs that thicken when chosen and swap in place.'),
    ('actions', 'Actions', 'Buttons & badges', 'Tag', 'Button IconButton Badge Kbd Chip', 'Buttons, badges, chips and key caps for the things people do most.'),
    ('cards', 'Actions', 'Cards & breadcrumbs', 'LayoutGrid', 'Card Breadcrumb Divider', 'Groups of related content, and the path that led to them.'),
    ('tabs', 'Actions', 'Tabs & accordion', 'PanelRight', 'Segmented TabsSubtle Accordion', 'Switch between views, or open one section at a time.'),
    ('feedback', 'Actions', 'Feedback', 'Info', 'Banner Toast Tooltip TooltipGroup', 'Messages that say what happened and offer a way back.'),
    ('choices', 'Inputs', 'Choice controls', 'CircleCheck', 'Checkbox CheckboxGroup RadioGroup Switch', 'Checkboxes, radio buttons and switches with backgrounds that merge.'),
    ('sliders', 'Inputs', 'Sliders', 'Sliders', 'Slider Range', 'Pick a value or a range by dragging, with steps and live readouts.'),
    ('fields', 'Inputs', 'Inputs & fields', 'Pencil', 'Input InputGroup InputCopy InputPassword Textarea Field Fieldset', 'Text inputs with labels, hints, errors and actions in the field.'),
    ('settings', 'Inputs', 'Settings', 'Settings', 'SettingsRow SettingsGroup NumberField InputNumber', 'Rows of preferences with number fields and live previews.'),
    ('select', 'Inputs', 'Select & combobox', 'ChevronsUpDown', 'Select Combobox Autocomplete', 'Choose from a list, or type to narrow it down.'),
    ('calendar', 'Inputs', 'Calendar', 'Calendar', 'MonthGrid DatePicker Time', 'Pick a day in a month grid or from a popover.'),
    ('colors', 'Inputs', 'Color picker', 'Sun', 'ColorPicker Swatch', 'Choose a color from swatches, channels or a hex value.'),
    ('menus', 'Overlays', 'Menus', 'Menu', 'Menu Dropdown DropdownSearch DropdownSub ContextMenu CommandMenu NavigationMenu Popover', 'Dropdowns, context menus and a command menu with full keyboard paths.'),
    ('dialogs', 'Overlays', 'Dialogs', 'MessageSquare', 'Dialog DialogSidebar Popup MobileDrawer Confirmation', 'Focused decisions above the page, with focus that returns where it came from.'),
    ('table', 'Data', 'Tables', 'Table', 'Table', 'Rows and columns with sorting, selection and one gliding highlight.'),
    ('data', 'Data', 'Data table', 'ListOrdered', 'DataTable Columns Filters Views Sort', 'Filter, sort, edit and save views of a larger set.'),
    ('sidebar', 'Workspace', 'Sidebar', 'PanelLeft', 'SidebarApp SidebarWorkspaceHeader SidebarSearchField SidebarUserFooter SidebarInsetTopbar SidebarMenuGrid Chrome', 'Navigation for an application, from the workspace switcher to the account row.'),
    ('workbench', 'Workspace', 'Workbench', 'Folder', 'Toolbar WorkbenchSidebar WorkbenchBody WorkbenchActionBand PaneHeader ResultRow', 'Panes, toolbars and status bars for tools people keep open all day.'),
    ('board', 'Workspace', 'Board', 'Archive', 'BoardColumn BoardCard', 'Cards that move between columns by hand or from the keyboard.'),
    ('chat', 'Conversation', 'Chat', 'Send', 'ChatMessage InputMessage MessageScroller FileThumbnail QueuedStack', 'Messages, attachments and a composer with queued drafts.'),
    ('questions', 'Conversation', 'Questions & steps', 'Lightbulb', 'AskUserQuestions CarouselDots ThinkingIndicator ThinkingSteps', 'Ask for a decision, and show the work while it happens.'),
    ('code', 'Conversation', 'Code block', 'Code', 'CodeBlock', 'Code in a block that can be read, scrolled and copied.'),
]

if __name__ == '__main__':
    out = ['namespace fluid_gallery', '', '@derive(Copy, Eq, Show)', 'pub enum Page {']
    out.extend(f'    {key.title()},' for key, *_ in pages)
    out.extend(['}', '', 'pub fn pages() -> Vec<Page> {', '    [' + ', '.join(f'.{key.title()}' for key, *_ in pages) + ']', '}'])
    for signature, expression in [
        ('Page.title(p: Page) -> str', lambda k,g,t,i,s,d: f'"{t}"'),
        ('Page.glyph(p: Page) -> zrowui_fluidkit.IconName', lambda k,g,t,i,s,d: f'.{i}'),
        ('Page.about(p: Page) -> str', lambda k,g,t,i,s,d: f'"{d}"'),
        ('Page.group(p: Page) -> str', lambda k,g,t,i,s,d: f'"{g}"'),
        ('Page.keywords(p: Page) -> str', lambda k,g,t,i,s,d: f'"{t.lower()} {g.lower()} {s.lower()}"'),
        ('page_body(p: Page, k: zrowui_fluidkit.Kit, mut s: State) -> zrowui_ui.View<Msg>', lambda k,g,t,i,s,d: f"{k}_page(k, {'mut ' if k in parts else ''}s)"),
    ]:
        out.extend(['', f'pub fn {signature} {{', '    match p {'])
        out.extend(f'        .{row[0].title()} => {expression(*row)}' for row in pages)
        out.extend(['    }', '}'])
    Path(__file__).resolve().parents[1].joinpath('pkg/gallery/catalog.blood').write_text('\n'.join(out)+'\n')
