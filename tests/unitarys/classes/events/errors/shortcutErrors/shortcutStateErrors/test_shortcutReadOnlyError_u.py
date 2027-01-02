"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutReadOnlyError
    target = ShortcutTarget()
    mothers = (ShortcutStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "shortcutStateError",
        "event": "shortcut read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of shortcut read only error",
        "classDescription": "class contained all basic information/functinality of a shortcut read only error"
    }
