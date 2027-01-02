"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStorageErrors.failedRegisterGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "graphicThemeStorageError",
        "event": "failed register graphic theme",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed register graphic theme error"
    }
