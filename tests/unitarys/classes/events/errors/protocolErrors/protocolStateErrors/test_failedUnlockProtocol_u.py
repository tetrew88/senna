"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedUnlockProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockProtocol
    target = ProtocolTarget()
    mothers = (ProtocolStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolStateError",
        "event": "failed unlock protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock protocol error",
        "classDescription": "class contained all basic information/functinality of a failed unlock protocol error"
    }