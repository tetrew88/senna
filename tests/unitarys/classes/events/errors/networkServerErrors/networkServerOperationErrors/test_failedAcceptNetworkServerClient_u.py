"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedAcceptNetworkServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAcceptNetworkServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAcceptNetworkServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAcceptNetworkServerClient
    target = NetworkServerTarget()
    mothers = (NetworkServerOperationError,)
    defaultValues = {
        "networkServerClientName": "",
        "networkServerAction": "connect",
        "eventType": "networkServerOperationError",
        "event": "failed accept network server client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed accept network server client error",
        "classDescription": "class contained all basic information/functinality of a failed accept network server client error"
    }
