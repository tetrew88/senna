"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeSerializationErrors.failedDeserializeChildMode import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeChildMode_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeChildMode

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeChildMode
    target = ChildModeTarget()
    mothers = (ChildModeSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "childModeSerializationError",
        "event": "failed deserialize child mode",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize child mode error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize child mode error"
    }
