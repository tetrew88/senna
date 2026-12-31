"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedUpdateProtocolMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolMonitorTimeToLive
    target = ProtocolMonitorTarget()
    mothers = (FailedUpdateMonitorTimeToLive, ProtocolMonitorLifeCycleError)
    defaultValues = {
        "eventType": "protocolMonitorLifeCycleError",
        "event": "failed update protocol monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol monitor time to live error"
    }
