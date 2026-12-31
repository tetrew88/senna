"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolInactiveError
    target = ProtocolTarget()
    mothers = (ProtocolStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolStateError",
        "event": "protocol inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of protocol inactive error",
        "classDescription": "class contained all basic information/functinality of a protocol inactive error"
    }