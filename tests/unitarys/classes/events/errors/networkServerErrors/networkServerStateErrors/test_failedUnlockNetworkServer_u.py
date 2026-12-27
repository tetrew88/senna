"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedUnlockNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkServerStateError",
        "event": "failed unlock network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock network server error",
        "classDescription": "class contained all basic information/functinality of a failed unlock network server error"
    }
