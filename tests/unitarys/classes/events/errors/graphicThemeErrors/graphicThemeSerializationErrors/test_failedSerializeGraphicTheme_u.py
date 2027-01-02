"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeSerializationErrors.failedSerializeGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "graphicThemeSerializationError",
        "event": "failed serialize graphic theme",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed serialize graphic theme error"
    }
