"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutMetadataErrors.failedUpdateShortcutExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateShortcutExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateShortcutExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateShortcutExtraData
    target = ShortcutTarget()
    mothers = (ShortcutMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "shortcutMetadataError",
        "event": "failed update shortcut extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update shortcut extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update shortcut extra data error"
    }
