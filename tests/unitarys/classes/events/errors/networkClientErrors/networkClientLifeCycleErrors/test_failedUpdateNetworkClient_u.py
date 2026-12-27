"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedUpdateNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientLifeCycleError,)
    defaultValues = {
        "eventType": "networkClientLifeCycleError",
        "event": "failed update network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network client error",
        "classDescription": "class contained all basic information/functinality of a failed update network client error"
    }
