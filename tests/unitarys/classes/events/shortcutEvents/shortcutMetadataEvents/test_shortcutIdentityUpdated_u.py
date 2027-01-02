"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutMetadataEvents.shortcutIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutIdentityUpdated
    target = ShortcutTarget()
    mothers = (ShortcutMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "shortcutMetadataEvent",
        "event": "shortcut identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut identity updated event",
        "classDescription": "class contained all basic information/functinality of a shortcut identity updated event"
    }
