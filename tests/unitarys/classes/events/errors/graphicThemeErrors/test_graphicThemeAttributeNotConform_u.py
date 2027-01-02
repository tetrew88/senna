"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeAttributeNotConform
    target = GraphicThemeTarget()
    mothers = (ClassAttributeNotConform, GraphicThemeError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "graphicThemeError",
        "event": "graphic theme attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of graphic theme attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a graphic theme attribute not conform error"
    }
