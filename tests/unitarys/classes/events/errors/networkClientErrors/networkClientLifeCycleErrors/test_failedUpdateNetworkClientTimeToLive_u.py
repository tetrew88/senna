"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedUpdateNetworkClientTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkClientTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkClientTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkClientTimeToLive
    target = NetworkClientTarget()
    mothers = (NetworkClientLifeCycleError,)
    defaultValues = {
        "eventType": "networkClientLifeCycleError",
        "event": "failed update network client time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network client time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update network client time to live error"
    }
