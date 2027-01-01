"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busSerializationErrors.failedSerializeBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeBus
    target = BusTarget()
    mothers = (BusSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "busSerializationError",
        "event": "failed serialize bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize bus error",
        "classDescription": "class contained all basic information/functinality of a failed serialize bus error"
    }
