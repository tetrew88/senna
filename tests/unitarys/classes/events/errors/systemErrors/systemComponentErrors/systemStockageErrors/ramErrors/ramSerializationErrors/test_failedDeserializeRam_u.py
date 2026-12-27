"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramSerializationErrors.failedDeserializeRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeRam
    target = RamTarget()
    mothers = (FailedDeserializeSystemStockage, RamSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "ramSerializationError",
        "event": "failed deserialize ram",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize ram error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize ram error"
    }
