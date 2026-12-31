"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStorageErrors.failedRegisterProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedRegisterMonitor, ProtocolMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "protocolMonitorStorageError",
        "event": "failed register protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed register protocol monitor error"
    }
