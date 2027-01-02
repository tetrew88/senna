"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeTagsErrors.graphicThemeTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeTagsError
    target = GraphicThemeTarget()
    mothers = (ClassTagsError, GraphicThemeError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "graphicThemeTagsError",
        "event": "graphic theme tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of graphic theme tags error",
        "classDescription": "class contained all basic information/functinality of all graphic theme tags error of the core"
    }
