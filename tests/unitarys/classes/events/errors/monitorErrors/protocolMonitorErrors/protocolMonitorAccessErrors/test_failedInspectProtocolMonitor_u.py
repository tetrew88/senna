"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAccessErrors.failedInspectProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedInspectMonitor, ProtocolMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "protocolMonitorAccessError",
        "event": "failed inspect protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect protocol monitor error"
    }
