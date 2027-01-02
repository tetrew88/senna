"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeOperationErrors.graphicThemeNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeNotFound
    target = GraphicThemeTarget()
    mothers = (GraphicThemeOperationError,)
    defaultValues = {
        "graphicThemeAction": "search",
        "eventType": "graphicThemeOperationError",
        "event": "graphic theme not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of graphic theme not found error",
        "classDescription": "class contained all basic information/functinality of a graphic theme not found error"
    }
