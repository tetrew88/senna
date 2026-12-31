"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedChangeProtocolPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProtocolPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProtocolPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProtocolPriority
    target = ProtocolTarget()
    mothers = (ProtocolStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "protocolStateError",
        "event": "failed change protocol priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change protocol priority error",
        "classDescription": "class contained all basic information/functinality of a failed change protocol priority error"
    }