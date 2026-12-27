"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedUnlockServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockServerClient
    target = ServerClientTarget()
    mothers = (ServerClientStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "serverClientStateError",
        "event": "failed unlock server client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock server client error",
        "classDescription": "class contained all basic information/functinality of a failed unlock server client error"
    }
