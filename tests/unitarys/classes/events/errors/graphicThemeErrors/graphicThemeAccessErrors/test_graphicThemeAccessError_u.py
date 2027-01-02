"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAccessErrors.graphicThemeAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeAccessError
    target = GraphicThemeTarget()
    mothers = (ClassAccessError, GraphicThemeError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "graphicThemeAccessError",
        "event": "graphic theme access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of graphic theme access error",
        "classDescription": "class contained all basic information/functinality of all graphic theme access error of the core"
    }
