"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAccessErrors.failedInspectGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "graphicThemeAccessError",
        "event": "failed inspect graphic theme",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed inspect graphic theme error"
    }
