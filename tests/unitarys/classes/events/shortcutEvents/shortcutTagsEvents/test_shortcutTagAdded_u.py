"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutTagsEvents.shortcutTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutTagAdded
    target = ShortcutTarget()
    mothers = (ShortcutTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "shortcutTagsEvent",
        "event": "shortcut tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut tag added event",
        "classDescription": "class contained all basic information/functinality of a shortcut tag added event"
    }
