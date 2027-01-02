"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeOperationErrors.graphicThemeOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeOperationError
    target = GraphicThemeTarget()
    mothers = (GraphicThemeOperationEvent, GraphicThemeError)
    defaultValues = {
        "graphicThemeAction": "",
        "eventType": "graphicThemeOperationError",
        "event": "graphic theme operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme operation error",
        "classDescription": "class contained all basic information/functinality of all graphic theme operation error of the core"
    }
