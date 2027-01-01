"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusReadOnlyError
    target = BusTarget()
    mothers = (BusStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "busStateError",
        "event": "bus read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of bus read only error",
        "classDescription": "class contained all basic information/functinality of a bus read only error"
    }
