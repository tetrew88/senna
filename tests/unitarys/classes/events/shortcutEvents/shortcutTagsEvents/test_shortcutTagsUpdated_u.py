"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutTagsEvents.shortcutTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutTagsUpdated
    target = ShortcutTarget()
    mothers = (ShortcutTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "shortcutTagsEvent",
        "event": "shortcut tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut tags updated event",
        "classDescription": "class contained all basic information/functinality of a shortcut tags updated event"
    }
