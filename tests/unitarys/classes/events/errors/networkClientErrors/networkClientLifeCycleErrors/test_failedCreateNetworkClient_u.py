"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedCreateNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientLifeCycleError,)
    defaultValues = {
        "eventType": "networkClientLifeCycleError",
        "event": "failed create network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create network client error",
        "classDescription": "class contained all basic information/functinality of a failed create network client error"
    }
