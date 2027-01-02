"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedCreateGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeLifeCycleError,)
    defaultValues = {
        "eventType": "graphicThemeLifeCycleError",
        "event": "failed create graphic theme",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed create graphic theme error"
    }
