"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutOperationErrors.shortcutOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutOperationError
    target = ShortcutTarget()
    mothers = (ShortcutOperationEvent, ShortcutError)
    defaultValues = {
        "shortcutOperation": "",
        "eventType": "shortcutOperationError",
        "event": "shortcut operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut operation error",
        "classDescription": "class contained all basic information/functinality of all shortcut operation error of the core"
    }
