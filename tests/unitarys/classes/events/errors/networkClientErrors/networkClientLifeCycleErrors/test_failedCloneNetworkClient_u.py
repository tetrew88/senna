"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedCloneNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientLifeCycleError,)
    defaultValues = {
        "eventType": "networkClientLifeCycleError",
        "event": "failed clone network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone network client error",
        "classDescription": "class contained all basic information/functinality of a failed clone network client error"
    }
