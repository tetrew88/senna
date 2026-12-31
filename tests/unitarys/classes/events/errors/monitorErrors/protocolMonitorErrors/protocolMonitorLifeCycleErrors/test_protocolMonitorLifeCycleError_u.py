"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.protocolMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorLifeCycleError
    target = ProtocolMonitorTarget()
    mothers = (MonitorLifeCycleError, ProtocolMonitorError)
    defaultValues = {
        "eventType": "protocolMonitorLifeCycleError",
        "event": "protocol monitor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol monitor life cycle error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor life cycle error"
    }
