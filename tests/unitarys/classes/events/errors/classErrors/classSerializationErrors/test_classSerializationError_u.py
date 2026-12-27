"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classSerializationErrors.classSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassSerializationError
    target = MainClassTarget()
    mothers = (ClassSerializationEvent, ClassError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "classSerializationError",
        "event": "class serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of class serialization error",
        "classDescription": "class contained all basic information/functinality of all class serialization error of the core"
    }
