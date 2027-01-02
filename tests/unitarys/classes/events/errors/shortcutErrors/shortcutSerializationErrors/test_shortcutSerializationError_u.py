"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutSerializationErrors.shortcutSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutSerializationError
    target = ShortcutTarget()
    mothers = (ClassSerializationError, ShortcutError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "shortcutSerializationError",
        "event": "shortcut serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of shortcut serialization error",
        "classDescription": "class contained all basic information/functinality of all shortcut serialization error of the core"
    }
