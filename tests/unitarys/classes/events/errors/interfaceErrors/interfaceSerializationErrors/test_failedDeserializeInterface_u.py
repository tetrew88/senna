"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceSerializationErrors.failedDeserializeInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeInterface
    target = InterfaceTarget()
    mothers = (InterfaceSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "interfaceSerializationError",
        "event": "failed deserialize interface",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize interface error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize interface error"
    }
