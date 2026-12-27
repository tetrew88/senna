"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramSerializationErrors.ramSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamSerializationError
    target = RamTarget()
    mothers = (SystemStockageSerializationError, RamError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "ramSerializationError",
        "event": "ram serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of ram serialization error",
        "classDescription": "class contained all basic information/functinality of a ram serialization error"
    }
