"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedStopNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientOperationError,)
    defaultValues = {
        "networkClientAction": "stop",
        "eventType": "networkClientOperationError",
        "event": "failed stop network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop network client error",
        "classDescription": "class contained all basic information/functinality of a failed stop network client error"
    }
