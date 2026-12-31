"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedActivateProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateProtocol
    target = ProtocolTarget()
    mothers = (ProtocolStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolStateError",
        "event": "failed activate protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate protocol error",
        "classDescription": "class contained all basic information/functinality of a failed activate protocol error"
    }