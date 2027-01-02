"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeLifeCycleErrors.graphicThemeLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeLifeCycleError
    target = GraphicThemeTarget()
    mothers = (ClassLifeCycleError, GraphicThemeError)
    defaultValues = {
        "eventType": "graphicThemeLifeCycleError",
        "event": "graphic theme life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of graphic theme life cycle error",
        "classDescription": "class contained all basic information/functinality of all graphic theme life cycle error of the core"
    }
