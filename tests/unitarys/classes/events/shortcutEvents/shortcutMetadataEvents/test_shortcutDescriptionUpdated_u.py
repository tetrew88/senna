"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutMetadataEvents.shortcutDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutDescriptionUpdated
    target = ShortcutTarget()
    mothers = (ShortcutMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "shortcutMetadataEvent",
        "event": "shortcut description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut description updated event",
        "classDescription": "class contained all basic information/functinality of a shortcut description updated event"
    }
