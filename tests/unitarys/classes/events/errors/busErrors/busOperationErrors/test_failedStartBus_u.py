"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.failedStartBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartBus
    target = BusTarget()
    mothers = (BusOperationError,)
    defaultValues = {
        "busSubscriberName": "",
        "busAction": "start",
        "eventType": "busOperationError",
        "event": "failed start bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start bus error",
        "classDescription": "class contained all basic information/functinality of a failed start bus error"
    }
