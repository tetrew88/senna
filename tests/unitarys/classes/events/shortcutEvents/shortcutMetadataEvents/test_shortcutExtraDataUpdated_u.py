"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutMetadataEvents.shortcutExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutExtraDataUpdated
    target = ShortcutTarget()
    mothers = (ShortcutMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "shortcutMetadataEvent",
        "event": "shortcut extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut extra data updated event",
        "classDescription": "class contained all basic information/functinality of a shortcut extra data updated event"
    }
