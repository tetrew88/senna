"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedUpdateHostPairingTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHostPairingTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHostPairingTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHostPairingTimeToLive
    target = HostPairingTarget()
    mothers = (HostPairingLifeCycleError,)
    defaultValues = {
        "eventType": "hostPairingLifeCycleError",
        "event": "failed update host pairing time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update host pairing time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update host pairing time to live error"
    }
