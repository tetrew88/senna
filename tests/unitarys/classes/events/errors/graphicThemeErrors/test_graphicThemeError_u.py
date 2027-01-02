"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeError
    target = GraphicThemeTarget()
    mothers = (GraphicThemeEvent, ClassError)
    defaultValues = {
        "eventType": "graphicThemeError",
        "event": "graphic theme error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme error",
        "classDescription": "class contained all basic information/functinality of all graphic theme error of the core"
    }
