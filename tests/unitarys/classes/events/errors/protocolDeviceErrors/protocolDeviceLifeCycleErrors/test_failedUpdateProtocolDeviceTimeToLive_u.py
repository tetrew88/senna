"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedUpdateProtocolDeviceTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolDeviceTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolDeviceTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolDeviceTimeToLive
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceLifeCycleError,)
    defaultValues = {
        "eventType": "protocolDeviceLifeCycleError",
        "event": "failed update protocol device time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol device time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol device time to live error"
    }