"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.shortcutExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutExpiredError
    target = ShortcutTarget()
    mothers = (ShortcutLifeCycleError,)
    defaultValues = {
        "eventType": "shortcutLifeCycleError",
        "event": "shortcut expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of shortcut expired error",
        "classDescription": "class contained all basic information/functinality of a shortcut expired error"
    }
