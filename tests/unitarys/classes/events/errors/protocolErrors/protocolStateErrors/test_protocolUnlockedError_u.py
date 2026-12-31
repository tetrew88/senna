"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolUnlockedError
    target = ProtocolTarget()
    mothers = (ProtocolStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolStateError",
        "event": "protocol unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of protocol unlocked error",
        "classDescription": "class contained all basic information/functinality of a protocol unlocked error"
    }