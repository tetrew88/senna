"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedActivateNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkServerStateError",
        "event": "failed activate network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate network server error",
        "classDescription": "class contained all basic information/functinality of a failed activate network server error"
    }
