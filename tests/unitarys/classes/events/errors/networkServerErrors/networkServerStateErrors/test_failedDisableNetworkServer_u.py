"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedDisableNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkServerStateError",
        "event": "failed disable network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable network server error",
        "classDescription": "class contained all basic information/functinality of a failed disable network server error"
    }
