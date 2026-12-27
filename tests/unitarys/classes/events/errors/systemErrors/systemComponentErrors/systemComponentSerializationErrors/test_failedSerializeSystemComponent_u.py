"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentSerializationErrors.failedSerializeSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemComponentSerializationError",
        "event": "failed serialize system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize system component error",
        "classDescription": "class contained all basic information/functinality of a failed serialize system component error"
    }
