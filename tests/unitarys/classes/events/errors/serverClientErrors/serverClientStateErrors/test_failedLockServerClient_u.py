"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedLockServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockServerClient
    target = ServerClientTarget()
    mothers = (ServerClientStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "serverClientStateError",
        "event": "failed lock server client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock server client error",
        "classDescription": "class contained all basic information/functinality of a failed lock server client error"
    }
