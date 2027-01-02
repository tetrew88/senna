"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeTagsErrors.failedAddGraphicThemeTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddGraphicThemeTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddGraphicThemeTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddGraphicThemeTag
    target = GraphicThemeTarget()
    mothers = (GraphicThemeTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "graphicThemeTagsError",
        "event": "failed add graphic theme tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add graphic theme tag error",
        "classDescription": "class contained all basic information/functinality of a failed add graphic theme tag error"
    }
