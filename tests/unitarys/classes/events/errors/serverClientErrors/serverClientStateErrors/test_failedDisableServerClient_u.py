"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedDisableServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableServerClient
    target = ServerClientTarget()
    mothers = (ServerClientStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "serverClientStateError",
        "event": "failed disable server client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable server client error",
        "classDescription": "class contained all basic information/functinality of a failed disable server client error"
    }
