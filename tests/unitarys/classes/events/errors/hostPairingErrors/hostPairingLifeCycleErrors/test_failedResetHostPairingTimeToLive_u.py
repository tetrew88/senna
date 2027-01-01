"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedResetHostPairingTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetHostPairingTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetHostPairingTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetHostPairingTimeToLive
    target = HostPairingTarget()
    mothers = (HostPairingLifeCycleError,)
    defaultValues = {
        "eventType": "hostPairingLifeCycleError",
        "event": "failed reset host pairing time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset host pairing time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset host pairing time to live error"
    }
