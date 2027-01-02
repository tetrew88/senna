"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutOperationErrors.shortcutNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutNotFound
    target = ShortcutTarget()
    mothers = (ShortcutOperationError,)
    defaultValues = {
        "shortcutOperation": "search",
        "eventType": "shortcutOperationError",
        "event": "shortcut not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of shortcut not found error",
        "classDescription": "class contained all basic information/functinality of a shortcut not found error"
    }
