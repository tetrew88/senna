"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutOperationErrors.shortcutAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutAlreadyExists
    target = ShortcutTarget()
    mothers = (ShortcutOperationError,)
    defaultValues = {
        "shortcutOperation": "register",
        "eventType": "shortcutOperationError",
        "event": "shortcut already exists",
        "eventCode": CODE_CONFLICT,
        "eventLevel": 2,
        "description": "instance of shortcut already exists error",
        "classDescription": "class contained all basic information/functinality of a shortcut already exists error"
    }
