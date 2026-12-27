"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classSerializationErrors.failedDeserializeClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeClass
    target = MainClassTarget()
    mothers = (ClassSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "classSerializationError",
        "event": "failed deserialize class",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize class error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize class error"
    }
