"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedConnectNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedConnectNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedConnectNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedConnectNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientOperationError,)
    defaultValues = {
        "networkClientAction": "connect",
        "eventType": "networkClientOperationError",
        "event": "failed connect network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed connect network client error",
        "classDescription": "class contained all basic information/functinality of a failed connect network client error"
    }
