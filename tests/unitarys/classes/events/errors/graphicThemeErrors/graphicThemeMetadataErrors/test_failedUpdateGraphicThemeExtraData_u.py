"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeMetadataErrors.failedUpdateGraphicThemeExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateGraphicThemeExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateGraphicThemeExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateGraphicThemeExtraData
    target = GraphicThemeTarget()
    mothers = (GraphicThemeMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "graphicThemeMetadataError",
        "event": "failed update graphic theme extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update graphic theme extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update graphic theme extra data error"
    }
