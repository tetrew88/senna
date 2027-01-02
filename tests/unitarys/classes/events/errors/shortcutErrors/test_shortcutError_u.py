"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutError
    target = ShortcutTarget()
    mothers = (ShortcutEvent, ClassError)
    defaultValues = {
        "eventType": "shortcutError",
        "event": "shortcut error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of shortcut error",
        "classDescription": "class contained all basic information/functinality of all shortcut error of the core"
    }
