"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramSerializationErrors.failedSerializeRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeRam
    target = RamTarget()
    mothers = (FailedSerializeSystemStockage, RamSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "ramSerializationError",
        "event": "failed serialize ram",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize ram error",
        "classDescription": "class contained all basic information/functinality of a failed serialize ram error"
    }
