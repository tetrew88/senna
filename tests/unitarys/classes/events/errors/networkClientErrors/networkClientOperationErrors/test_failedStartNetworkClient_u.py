"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedStartNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientOperationError,)
    defaultValues = {
        "networkClientAction": "start",
        "eventType": "networkClientOperationError",
        "event": "failed start network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start network client error",
        "classDescription": "class contained all basic information/functinality of a failed start network client error"
    }
