"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedStartNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerOperationError,)
    defaultValues = {
        "networkServerClientName": "",
        "networkServerAction": "start",
        "eventType": "networkServerOperationError",
        "event": "failed start network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start network server error",
        "classDescription": "class contained all basic information/functinality of a failed start network server error"
    }
