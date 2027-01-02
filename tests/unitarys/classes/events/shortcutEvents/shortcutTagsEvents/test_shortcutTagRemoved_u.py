"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutTagsEvents.shortcutTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutTagRemoved
    target = ShortcutTarget()
    mothers = (ShortcutTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "shortcutTagsEvent",
        "event": "shortcut tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut tag removed event",
        "classDescription": "class contained all basic information/functinality of a shortcut tag removed event"
    }
