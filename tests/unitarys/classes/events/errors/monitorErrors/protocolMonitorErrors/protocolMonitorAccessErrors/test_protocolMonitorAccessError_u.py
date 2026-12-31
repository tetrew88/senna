"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAccessErrors.protocolMonitorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorAccessError
    target = ProtocolMonitorTarget()
    mothers = (MonitorAccessError, ProtocolMonitorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "protocolMonitorAccessError",
        "event": "protocol monitor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of protocol monitor access error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor access error"
    }
