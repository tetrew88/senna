"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedUpdateProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedUpdateMonitor, ProtocolMonitorLifeCycleError)
    defaultValues = {
        "eventType": "protocolMonitorLifeCycleError",
        "event": "failed update protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol monitor error"
    }
