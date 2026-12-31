"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedDisableProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedDisableMonitor, ProtocolMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolMonitorStateError",
        "event": "failed disable protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed disable protocol monitor error"
    }
