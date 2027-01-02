"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedUpdateGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeLifeCycleError,)
    defaultValues = {
        "eventType": "graphicThemeLifeCycleError",
        "event": "failed update graphic theme",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed update graphic theme error"
    }
