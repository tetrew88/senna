"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedActivateProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedActivateMonitor, ProtocolMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolMonitorStateError",
        "event": "failed activate protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed activate protocol monitor error"
    }
