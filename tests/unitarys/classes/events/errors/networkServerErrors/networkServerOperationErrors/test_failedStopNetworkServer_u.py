"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedStopNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerOperationError,)
    defaultValues = {
        "networkServerClientName": "",
        "networkServerAction": "stop",
        "eventType": "networkServerOperationError",
        "event": "failed stop network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop network server error",
        "classDescription": "class contained all basic information/functinality of a failed stop network server error"
    }
