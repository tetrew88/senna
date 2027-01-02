"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedUpdateGraphicThemeTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateGraphicThemeTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateGraphicThemeTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateGraphicThemeTimeToLive
    target = GraphicThemeTarget()
    mothers = (GraphicThemeLifeCycleError,)
    defaultValues = {
        "eventType": "graphicThemeLifeCycleError",
        "event": "failed update graphic theme time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update graphic theme time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update graphic theme time to live error"
    }
