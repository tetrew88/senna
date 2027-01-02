"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutMetadataEvents.shortcutSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutSourceNameUpdated
    target = ShortcutTarget()
    mothers = (ShortcutMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "shortcutMetadataEvent",
        "event": "shortcut source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut source name updated event",
        "classDescription": "class contained all basic information/functinality of a shortcut source name updated event"
    }
