"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeMetadataErrors.failedUpdateGraphicThemeIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateGraphicThemeIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateGraphicThemeIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateGraphicThemeIdentity
    target = GraphicThemeTarget()
    mothers = (GraphicThemeMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "graphicThemeMetadataError",
        "event": "failed update graphic theme identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update graphic theme identity error",
        "classDescription": "class contained all basic information/functinality of a failed update graphic theme identity error"
    }
