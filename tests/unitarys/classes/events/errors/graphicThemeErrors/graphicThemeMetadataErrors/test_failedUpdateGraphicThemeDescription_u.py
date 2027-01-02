"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeMetadataErrors.failedUpdateGraphicThemeDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateGraphicThemeDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateGraphicThemeDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateGraphicThemeDescription
    target = GraphicThemeTarget()
    mothers = (GraphicThemeMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "graphicThemeMetadataError",
        "event": "failed update graphic theme description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update graphic theme description error",
        "classDescription": "class contained all basic information/functinality of a failed update graphic theme description error"
    }
