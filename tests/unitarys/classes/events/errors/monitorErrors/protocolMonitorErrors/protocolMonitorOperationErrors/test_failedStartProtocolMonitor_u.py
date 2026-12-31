"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorOperationErrors.failedStartProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedStartMonitor, ProtocolMonitorOperationError)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "protocolMonitorOperationError",
        "event": "failed start protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed start protocol monitor error"
    }
