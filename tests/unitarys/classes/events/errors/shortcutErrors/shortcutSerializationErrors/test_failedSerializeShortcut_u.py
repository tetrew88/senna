"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutSerializationErrors.failedSerializeShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeShortcut
    target = ShortcutTarget()
    mothers = (ShortcutSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "shortcutSerializationError",
        "event": "failed serialize shortcut",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed serialize shortcut error"
    }
