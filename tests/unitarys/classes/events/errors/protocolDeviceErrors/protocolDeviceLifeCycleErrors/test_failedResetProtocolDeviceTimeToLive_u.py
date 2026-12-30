"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedResetProtocolDeviceTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetProtocolDeviceTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetProtocolDeviceTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetProtocolDeviceTimeToLive
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceLifeCycleError,)
    defaultValues = {
        "eventType": "protocolDeviceLifeCycleError",
        "event": "failed reset protocol device time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset protocol device time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset protocol device time to live error"
    }