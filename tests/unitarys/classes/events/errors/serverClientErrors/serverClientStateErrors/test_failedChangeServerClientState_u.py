"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedChangeServerClientState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeServerClientState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeServerClientState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeServerClientState
    target = ServerClientTarget()
    mothers = (ServerClientStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "serverClientStateError",
        "event": "failed change server client state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change server client state error",
        "classDescription": "class contained all basic information/functinality of a failed change server client state error"
    }
