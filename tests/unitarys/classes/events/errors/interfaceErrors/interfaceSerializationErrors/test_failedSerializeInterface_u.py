"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceSerializationErrors.failedSerializeInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeInterface
    target = InterfaceTarget()
    mothers = (InterfaceSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "interfaceSerializationError",
        "event": "failed serialize interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize interface error",
        "classDescription": "class contained all basic information/functinality of a failed serialize interface error"
    }
