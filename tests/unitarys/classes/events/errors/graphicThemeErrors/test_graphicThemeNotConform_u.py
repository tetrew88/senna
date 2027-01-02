"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeNotConform
    target = GraphicThemeTarget()
    mothers = (ClassNotConform, GraphicThemeError)
    defaultValues = {
        "eventType": "graphicThemeError",
        "event": "graphic theme not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of graphic theme not conform error",
        "classDescription": "class contained all basic information/functinality of a graphic theme not conform error"
    }
