"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusStateError
    target = BusTarget()
    mothers = (ClassStateError, BusError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "busStateError",
        "event": "bus state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus state error",
        "classDescription": "class contained all basic information/functinality of all bus state error of the core"
    }
