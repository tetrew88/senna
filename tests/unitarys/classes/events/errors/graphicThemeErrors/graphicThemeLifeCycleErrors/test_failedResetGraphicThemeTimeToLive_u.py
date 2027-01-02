"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedResetGraphicThemeTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetGraphicThemeTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetGraphicThemeTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetGraphicThemeTimeToLive
    target = GraphicThemeTarget()
    mothers = (GraphicThemeLifeCycleError,)
    defaultValues = {
        "eventType": "graphicThemeLifeCycleError",
        "event": "failed reset graphic theme time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset graphic theme time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset graphic theme time to live error"
    }
