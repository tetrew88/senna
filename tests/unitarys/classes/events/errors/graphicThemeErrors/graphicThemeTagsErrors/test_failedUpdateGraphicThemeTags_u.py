"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeTagsErrors.failedUpdateGraphicThemeTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateGraphicThemeTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateGraphicThemeTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateGraphicThemeTags
    target = GraphicThemeTarget()
    mothers = (GraphicThemeTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "graphicThemeTagsError",
        "event": "failed update graphic theme tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update graphic theme tags error",
        "classDescription": "class contained all basic information/functinality of a failed update graphic theme tags error"
    }
