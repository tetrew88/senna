"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedLockProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockProtocol
    target = ProtocolTarget()
    mothers = (ProtocolStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolStateError",
        "event": "failed lock protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock protocol error",
        "classDescription": "class contained all basic information/functinality of a failed lock protocol error"
    }