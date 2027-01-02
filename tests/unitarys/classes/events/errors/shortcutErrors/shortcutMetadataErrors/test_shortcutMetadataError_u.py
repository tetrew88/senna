"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutMetadataErrors.shortcutMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutMetadataError
    target = ShortcutTarget()
    mothers = (ClassMetadataError, ShortcutError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "shortcutMetadataError",
        "event": "shortcut metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of shortcut metadata error",
        "classDescription": "class contained all basic information/functinality of all shortcut metadata error of the core"
    }
