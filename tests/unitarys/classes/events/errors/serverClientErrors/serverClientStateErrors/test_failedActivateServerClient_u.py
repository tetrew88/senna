"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedActivateServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateServerClient
    target = ServerClientTarget()
    mothers = (ServerClientStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "serverClientStateError",
        "event": "failed activate server client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate server client error",
        "classDescription": "class contained all basic information/functinality of a failed activate server client error"
    }
