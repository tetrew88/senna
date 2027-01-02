"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutMetadataErrors.failedUpdateShortcutSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateShortcutSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateShortcutSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateShortcutSourceName
    target = ShortcutTarget()
    mothers = (ShortcutMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "shortcutMetadataError",
        "event": "failed update shortcut source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update shortcut source name error",
        "classDescription": "class contained all basic information/functinality of a failed update shortcut source name error"
    }
