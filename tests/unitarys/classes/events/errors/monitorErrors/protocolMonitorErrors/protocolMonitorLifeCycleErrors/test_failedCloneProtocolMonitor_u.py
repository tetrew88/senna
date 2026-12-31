"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedCloneProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedCloneMonitor, ProtocolMonitorLifeCycleError)
    defaultValues = {
        "eventType": "protocolMonitorLifeCycleError",
        "event": "failed clone protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed clone protocol monitor error"
    }
