"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.failedCloneGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeLifeCycleError,)
    defaultValues = {
        "eventType": "graphicThemeLifeCycleError",
        "event": "failed clone graphic theme",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed clone graphic theme error"
    }
