"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.failedStopBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopBus
    target = BusTarget()
    mothers = (BusOperationError,)
    defaultValues = {
        "busSubscriberName": "",
        "busAction": "stop",
        "eventType": "busOperationError",
        "event": "failed stop bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop bus error",
        "classDescription": "class contained all basic information/functinality of a failed stop bus error"
    }
