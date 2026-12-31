"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_protocolMonitorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ProtocolMonitorCloned
    target = ProtocolMonitorTarget()
    mothers = (MonitorCloned, ProtocolMonitorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "protocolMonitorLifeCycleEvent",
        "event": "protocol monitor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor cloned event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor cloned event"
    }
