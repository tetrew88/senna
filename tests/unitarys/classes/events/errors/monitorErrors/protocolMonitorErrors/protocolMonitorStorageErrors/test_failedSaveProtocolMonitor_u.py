"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStorageErrors.failedSaveProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedSaveMonitor, ProtocolMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "protocolMonitorStorageError",
        "event": "failed save protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed save protocol monitor error"
    }
