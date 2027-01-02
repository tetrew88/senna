"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutMetadataErrors.failedUpdateShortcutDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateShortcutDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateShortcutDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateShortcutDescription
    target = ShortcutTarget()
    mothers = (ShortcutMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "shortcutMetadataError",
        "event": "failed update shortcut description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update shortcut description error",
        "classDescription": "class contained all basic information/functinality of a failed update shortcut description error"
    }
