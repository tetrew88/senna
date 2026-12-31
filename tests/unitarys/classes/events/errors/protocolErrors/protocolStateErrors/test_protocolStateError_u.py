"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolStateError
    target = ProtocolTarget()
    mothers = (ClassStateError, ProtocolError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "protocolStateError",
        "event": "protocol state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol state error",
        "classDescription": "class contained all basic information/functinality of all protocol state error of the core"
    }