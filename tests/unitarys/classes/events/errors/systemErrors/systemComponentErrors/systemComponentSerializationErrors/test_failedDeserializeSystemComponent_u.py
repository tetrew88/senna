"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentSerializationErrors.failedDeserializeSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemComponentSerializationError",
        "event": "failed deserialize system component",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize system component error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize system component error"
    }
