"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.shortcutLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutLifeCycleError
    target = ShortcutTarget()
    mothers = (ClassLifeCycleError, ShortcutError)
    defaultValues = {
        "eventType": "shortcutLifeCycleError",
        "event": "shortcut life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of shortcut life cycle error",
        "classDescription": "class contained all basic information/functinality of all shortcut life cycle error of the core"
    }
