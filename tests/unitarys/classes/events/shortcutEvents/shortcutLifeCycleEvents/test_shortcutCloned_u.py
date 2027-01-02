"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutCloned import *
from tests.commons.commonOperationTests_u import *

class Test_shortcutCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ShortcutCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ShortcutCloned
    target = ShortcutTarget()
    mothers = (ShortcutLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "shortcutLifeCycleEvent",
        "event": "shortcut cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut cloned event",
        "classDescription": "class contained all basic information/functinality of a shortcut cloned event"
    }
