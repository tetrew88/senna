"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutAttributeNotConform
    target = ShortcutTarget()
    mothers = (ClassAttributeNotConform, ShortcutError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "shortcutError",
        "event": "shortcut attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of shortcut attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a shortcut attribute not conform error"
    }
