"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.graphicThemeExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeExpiredError
    target = GraphicThemeTarget()
    mothers = (GraphicThemeLifeCycleError,)
    defaultValues = {
        "eventType": "graphicThemeLifeCycleError",
        "event": "graphic theme expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of graphic theme expired error",
        "classDescription": "class contained all basic information/functinality of a graphic theme expired error"
    }
