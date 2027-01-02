"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeMetadataErrors.failedUpdateGraphicThemeSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateGraphicThemeSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateGraphicThemeSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateGraphicThemeSourceName
    target = GraphicThemeTarget()
    mothers = (GraphicThemeMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "graphicThemeMetadataError",
        "event": "failed update graphic theme source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update graphic theme source name error",
        "classDescription": "class contained all basic information/functinality of a failed update graphic theme source name error"
    }
