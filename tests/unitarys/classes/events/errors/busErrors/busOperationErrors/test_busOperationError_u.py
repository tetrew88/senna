"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.busOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusOperationError
    target = BusTarget()
    mothers = (BusOperationEvent, BusError)
    defaultValues = {
        "busSubscriberName": "",
        "busAction": "",
        "eventType": "busOperationError",
        "event": "bus operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus operation error",
        "classDescription": "class contained all basic information/functinality of all bus operation error of the core"
    }
