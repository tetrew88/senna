"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeOperationErrors.failedApplyGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedApplyGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedApplyGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedApplyGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeOperationError,)
    defaultValues = {
        "graphicThemeAction": "apply",
        "eventType": "graphicThemeOperationError",
        "event": "failed apply graphic theme",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed apply graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed apply graphic theme error"
    }
