"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostSerializationErrors.hostSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostSerializationError
    target = HostTarget()
    mothers = (ClassSerializationError, HostError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "hostSerializationError",
        "event": "host serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of host serialization error",
        "classDescription": "class contained all basic information/functinality of all host serialization error of the core"
    }
