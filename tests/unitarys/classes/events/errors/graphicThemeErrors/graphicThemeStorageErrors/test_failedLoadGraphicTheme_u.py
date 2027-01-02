"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.failedLoadGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "graphicThemeStorageError",
        "event": "failed load graphic theme",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed load graphic theme error"
    }
