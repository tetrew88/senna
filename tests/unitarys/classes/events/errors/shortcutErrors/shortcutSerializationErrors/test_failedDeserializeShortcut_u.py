"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutSerializationErrors.failedDeserializeShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeShortcut
    target = ShortcutTarget()
    mothers = (ShortcutSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "shortcutSerializationError",
        "event": "failed deserialize shortcut",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize shortcut error"
    }
