"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolActiveError
    target = ProtocolTarget()
    mothers = (ProtocolStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolStateError",
        "event": "protocol active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of protocol active error",
        "classDescription": "class contained all basic information/functinality of a protocol active error"
    }