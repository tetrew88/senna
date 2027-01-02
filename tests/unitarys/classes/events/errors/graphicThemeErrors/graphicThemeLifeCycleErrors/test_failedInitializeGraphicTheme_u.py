"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedInitializeGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeLifeCycleError,)
    defaultValues = {
        "eventType": "graphicThemeLifeCycleError",
        "event": "failed initialize graphic theme",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed initialize graphic theme error"
    }
