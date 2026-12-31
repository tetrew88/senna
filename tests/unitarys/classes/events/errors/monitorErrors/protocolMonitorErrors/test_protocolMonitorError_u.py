"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorError
    target = ProtocolMonitorTarget()
    mothers = (ProtocolMonitorEvent, MonitorError)
    defaultValues = {
        "eventType": "protocolMonitorError",
        "event": "protocol monitor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor error",
        "classDescription": "class contained all basic information/functinality of all protocol monitor error of the core"
    }
