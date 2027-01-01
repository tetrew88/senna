"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busSerializationErrors.busSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusSerializationError
    target = BusTarget()
    mothers = (ClassSerializationError, BusError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "busSerializationError",
        "event": "bus serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bus serialization error",
        "classDescription": "class contained all basic information/functinality of all bus serialization error of the core"
    }
