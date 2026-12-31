"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.protocolMonitorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorExpiredError
    target = ProtocolMonitorTarget()
    mothers = (MonitorExpiredError, ProtocolMonitorLifeCycleError)
    defaultValues = {
        "eventType": "protocolMonitorLifeCycleError",
        "event": "protocol monitor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of protocol monitor expired error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor expired error"
    }
