"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedChangeServerClientPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeServerClientPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeServerClientPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeServerClientPriority
    target = ServerClientTarget()
    mothers = (ServerClientStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "serverClientStateError",
        "event": "failed change server client priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change server client priority error",
        "classDescription": "class contained all basic information/functinality of a failed change server client priority error"
    }
