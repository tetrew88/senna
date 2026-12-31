"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedInitializeProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedInitializeMonitor, ProtocolMonitorLifeCycleError)
    defaultValues = {
        "eventType": "protocolMonitorLifeCycleError",
        "event": "failed initialize protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize protocol monitor error"
    }
