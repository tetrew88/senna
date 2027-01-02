"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceSerializationErrors.interfaceSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceSerializationError
    target = InterfaceTarget()
    mothers = (ClassSerializationError, InterfaceError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "interfaceSerializationError",
        "event": "interface serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of interface serialization error",
        "classDescription": "class contained all basic information/functinality of all interface serialization error of the core"
    }
