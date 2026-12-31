"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedDisableProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableProtocol
    target = ProtocolTarget()
    mothers = (ProtocolStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolStateError",
        "event": "failed disable protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable protocol error",
        "classDescription": "class contained all basic information/functinality of a failed disable protocol error"
    }