"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedLockNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkServerStateError",
        "event": "failed lock network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock network server error",
        "classDescription": "class contained all basic information/functinality of a failed lock network server error"
    }
