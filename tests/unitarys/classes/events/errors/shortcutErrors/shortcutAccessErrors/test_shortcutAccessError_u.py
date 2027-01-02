"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAccessErrors.shortcutAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutAccessError
    target = ShortcutTarget()
    mothers = (ClassAccessError, ShortcutError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "shortcutAccessError",
        "event": "shortcut access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of shortcut access error",
        "classDescription": "class contained all basic information/functinality of all shortcut access error of the core"
    }
