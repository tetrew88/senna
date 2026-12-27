"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedInitializeNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientLifeCycleError,)
    defaultValues = {
        "eventType": "networkClientLifeCycleError",
        "event": "failed initialize network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize network client error",
        "classDescription": "class contained all basic information/functinality of a failed initialize network client error"
    }
