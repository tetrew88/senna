"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.failedSaveGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "graphicThemeStorageError",
        "event": "failed save graphic theme",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed save graphic theme error"
    }
