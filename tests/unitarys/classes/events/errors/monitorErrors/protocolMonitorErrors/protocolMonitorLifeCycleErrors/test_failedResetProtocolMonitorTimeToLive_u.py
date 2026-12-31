"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedResetProtocolMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetProtocolMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetProtocolMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetProtocolMonitorTimeToLive
    target = ProtocolMonitorTarget()
    mothers = (FailedResetMonitorTimeToLive, ProtocolMonitorLifeCycleError)
    defaultValues = {
        "eventType": "protocolMonitorLifeCycleError",
        "event": "failed reset protocol monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset protocol monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset protocol monitor time to live error"
    }
