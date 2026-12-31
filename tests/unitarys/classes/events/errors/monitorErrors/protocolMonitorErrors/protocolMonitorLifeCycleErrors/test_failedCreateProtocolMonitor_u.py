"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedCreateProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedCreateMonitor, ProtocolMonitorLifeCycleError)
    defaultValues = {
        "eventType": "protocolMonitorLifeCycleError",
        "event": "failed create protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed create protocol monitor error"
    }
