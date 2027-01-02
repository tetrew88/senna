"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutAccessEvents.shortcutChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_shortcutChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ShortcutChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ShortcutChecksumVerified
    target = ShortcutTarget()
    mothers = (ShortcutAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "shortcutAccessEvent",
        "event": "shortcut checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut checksum verified event",
        "classDescription": "class contained all basic information/functinality of a shortcut checksum verified event"
    }
