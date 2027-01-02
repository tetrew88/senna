"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAccessErrors.failedInspectShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectShortcut
    target = ShortcutTarget()
    mothers = (ShortcutAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "shortcutAccessError",
        "event": "failed inspect shortcut",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed inspect shortcut error"
    }
