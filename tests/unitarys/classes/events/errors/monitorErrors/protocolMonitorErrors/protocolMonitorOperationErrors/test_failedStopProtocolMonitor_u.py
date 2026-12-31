"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorOperationErrors.failedStopProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedStopMonitor, ProtocolMonitorOperationError)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "protocolMonitorOperationError",
        "event": "failed stop protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed stop protocol monitor error"
    }
