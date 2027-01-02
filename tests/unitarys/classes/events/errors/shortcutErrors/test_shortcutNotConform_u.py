"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutNotConform
    target = ShortcutTarget()
    mothers = (ClassNotConform, ShortcutError)
    defaultValues = {
        "eventType": "shortcutError",
        "event": "shortcut not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of shortcut not conform error",
        "classDescription": "class contained all basic information/functinality of a shortcut not conform error"
    }
