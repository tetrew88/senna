"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAccessErrors.graphicThemeAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeAccessDenied
    target = GraphicThemeTarget()
    mothers = (GraphicThemeAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "graphicThemeAccessError",
        "event": "graphic theme access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of graphic theme access denied error",
        "classDescription": "class contained all basic information/functinality of a graphic theme access denied error"
    }
