"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeMetadataErrors.graphicThemeMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeMetadataError
    target = GraphicThemeTarget()
    mothers = (ClassMetadataError, GraphicThemeError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "graphicThemeMetadataError",
        "event": "graphic theme metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of graphic theme metadata error",
        "classDescription": "class contained all basic information/functinality of all graphic theme metadata error of the core"
    }
