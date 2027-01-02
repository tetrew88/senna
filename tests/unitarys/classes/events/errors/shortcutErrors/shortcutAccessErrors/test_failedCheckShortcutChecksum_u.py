"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAccessErrors.failedCheckShortcutChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckShortcutChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckShortcutChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckShortcutChecksum
    target = ShortcutTarget()
    mothers = (ShortcutAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "shortcutAccessError",
        "event": "failed check shortcut checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check shortcut checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check shortcut checksum error"
    }
