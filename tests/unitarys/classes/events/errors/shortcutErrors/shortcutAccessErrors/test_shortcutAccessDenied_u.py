"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAccessErrors.shortcutAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutAccessDenied
    target = ShortcutTarget()
    mothers = (ShortcutAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "shortcutAccessError",
        "event": "shortcut access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of shortcut access denied error",
        "classDescription": "class contained all basic information/functinality of a shortcut access denied error"
    }
