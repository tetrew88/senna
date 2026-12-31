"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStorageErrors.failedUnregisterProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedUnregisterMonitor, ProtocolMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "protocolMonitorStorageError",
        "event": "failed unregister protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister protocol monitor error"
    }
