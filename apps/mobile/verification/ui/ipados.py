"""Full-size iPad hosts keep production lists, navigation, sheets and composers readable."""
import json
import sys

import catalog
from driver import UI


ui = UI(sys.argv[1], sys.argv[2])


def screen_size(items):
    frames = [item.get('frame') for item in items if item.get('frame')]
    return (
        max(frame['x'] + frame['width'] for frame in frames),
        max(frame['y'] + frame['height'] for frame in frames),
    )


def wait_full_size_ipad():
    def matches(items):
        width, height = screen_size(items)
        return (width, height) if width >= 900 and height > width else None

    return ui.wait(matches, 'Expected a full-size portrait iPad host')


def assert_readable(identifier, screen_width, maximum=800):
    frame = ui.element(identifier)['frame']
    assert frame['width'] <= maximum, f'{identifier} is too wide: {frame}'
    center = frame['x'] + frame['width'] / 2
    assert abs(center - screen_width / 2) <= 24, f'{identifier} is not centered: {frame}'
    return frame


def assert_composer(input_identifier, screen_width, maximum=800):
    input_frame = ui.element(input_identifier)['frame']
    attach_frame = ui.element('session-attach')['frame']
    assert input_frame['width'] <= maximum, (
        f'{input_identifier} is too wide: {input_frame}'
    )
    leading = min(input_frame['x'], attach_frame['x'])
    trailing = max(
        input_frame['x'] + input_frame['width'],
        attach_frame['x'] + attach_frame['width'],
    )
    assert trailing - leading <= maximum, (
        f'{input_identifier} composer is too wide: {leading}...{trailing}'
    )
    center = (leading + trailing) / 2
    assert abs(center - screen_width / 2) <= 24, (
        f'{input_identifier} composer is not centered: {leading}...{trailing}'
    )


def navigation_stack(expected):
    probe = ui.element('ui-navigation-state')
    assert json.loads(probe['AXValue']) == expected, probe


def tap_create():
    buttons = [
        item
        for item in ui.state()
        if item.get('type') == 'Button' and item.get('frame')
    ]
    button = max(buttons, key=lambda item: item['frame']['y'])
    frame = button['frame']
    ui.axe(
        'tap',
        '-x', str(frame['x'] + frame['width'] / 2),
        '-y', str(frame['y'] + frame['height'] / 2),
        '--post-delay', '1',
    )


screen_width, screen_height = wait_full_size_ipad()
assert screen_width >= 900 and screen_height > screen_width, (
    screen_width,
    screen_height,
)
navigation_stack(['index'])
assert_readable('ui-design', screen_width)
ui.capture('ipad-inbox')

ui.axe('tap', '--id', 'ui-design', '--post-delay', '1')
ui.element('session-input')
navigation_stack(['index', 'presented/[presentationId]'])
assert_composer('session-input', screen_width)
ui.wait(
    lambda items: any((item.get('AXLabel') or '') == '用项目分组。' for item in items),
    'iPad session lost its production transcript',
)
ui.capture('ipad-session')

ui.axe('tap', '--id', 'BackButton', '--post-delay', '1')
navigation_stack(['index'])
assert_readable('ui-design', screen_width)
tap_create()
ui.element('create-session-input')
assert_composer('create-session-input', screen_width)
assert_readable('project', screen_width)
ui.capture('ipad-create-sheet')

close_label = catalog.text(
    'accessibility.closeSheet', title=catalog.text('create.title')
)
ui.axe('tap', '--label', close_label, '--post-delay', '1')
navigation_stack(['index'])
assert_readable('ui-design', screen_width)
ui.capture('ipad-return')

print(
    'PASS: the full-size iPad host preserves readable lists, push/back navigation, '
    'the production chat composer and the new-session form sheet composer.'
)
