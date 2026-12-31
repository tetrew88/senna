"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAccessErrors.protocolMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorAccessDenied
    target = ProtocolMonitorTarget()
    mothers = (MonitorAccessDenied, ProtocolMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "protocolMonitorAccessError",
        "event": "protocol monitor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of protocol monitor access denied error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor access denied error"
    }
