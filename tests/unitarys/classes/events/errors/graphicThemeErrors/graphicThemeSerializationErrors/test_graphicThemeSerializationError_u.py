"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeSerializationErrors.graphicThemeSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeSerializationError
    target = GraphicThemeTarget()
    mothers = (ClassSerializationError, GraphicThemeError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "graphicThemeSerializationError",
        "event": "graphic theme serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of graphic theme serialization error",
        "classDescription": "class contained all basic information/functinality of all graphic theme serialization error of the core"
    }
