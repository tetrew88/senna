"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutMetadataErrors.failedUpdateShortcutIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateShortcutIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateShortcutIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateShortcutIdentity
    target = ShortcutTarget()
    mothers = (ShortcutMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "shortcutMetadataError",
        "event": "failed update shortcut identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update shortcut identity error",
        "classDescription": "class contained all basic information/functinality of a failed update shortcut identity error"
    }
