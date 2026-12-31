"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStorageErrors.protocolMonitorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorStorageError
    target = ProtocolMonitorTarget()
    mothers = (MonitorStorageError, ProtocolMonitorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "protocolMonitorStorageError",
        "event": "protocol monitor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol monitor storage error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor storage error"
    }
