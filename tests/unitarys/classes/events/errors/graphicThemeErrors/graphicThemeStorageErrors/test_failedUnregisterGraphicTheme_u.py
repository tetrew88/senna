"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.failedUnregisterGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "graphicThemeStorageError",
        "event": "failed unregister graphic theme",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed unregister graphic theme error"
    }
