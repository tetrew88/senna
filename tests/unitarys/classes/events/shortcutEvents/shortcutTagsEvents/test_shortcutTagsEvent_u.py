"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutTagsEvents.shortcutTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutTagsEvent
    target = ShortcutTarget()
    mothers = (ClassTagsEvent, ShortcutEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "shortcutTagsEvent",
        "event": "shortcut tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut tags event",
        "classDescription": "class contained all basic information/functinality of a shortcut tags event"
    }
