"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedLockProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedLockMonitor, ProtocolMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolMonitorStateError",
        "event": "failed lock protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed lock protocol monitor error"
    }
