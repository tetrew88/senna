"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStorageErrors.failedLoadProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedLoadMonitor, ProtocolMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "protocolMonitorStorageError",
        "event": "failed load protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed load protocol monitor error"
    }
