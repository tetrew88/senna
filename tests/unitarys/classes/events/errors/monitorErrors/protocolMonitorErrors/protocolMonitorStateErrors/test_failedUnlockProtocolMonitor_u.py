"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedUnlockProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedUnlockMonitor, ProtocolMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolMonitorStateError",
        "event": "failed unlock protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unlock protocol monitor error"
    }
