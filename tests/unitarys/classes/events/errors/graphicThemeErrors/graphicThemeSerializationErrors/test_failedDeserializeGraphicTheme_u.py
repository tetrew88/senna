"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeSerializationErrors.failedDeserializeGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "graphicThemeSerializationError",
        "event": "failed deserialize graphic theme",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize graphic theme error"
    }
