"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedResetNetworkClientTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetNetworkClientTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetNetworkClientTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetNetworkClientTimeToLive
    target = NetworkClientTarget()
    mothers = (NetworkClientLifeCycleError,)
    defaultValues = {
        "eventType": "networkClientLifeCycleError",
        "event": "failed reset network client time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset network client time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset network client time to live error"
    }
