"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeTagsErrors.failedRemoveGraphicThemeTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveGraphicThemeTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveGraphicThemeTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveGraphicThemeTag
    target = GraphicThemeTarget()
    mothers = (GraphicThemeTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "graphicThemeTagsError",
        "event": "failed remove graphic theme tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove graphic theme tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove graphic theme tag error"
    }
