"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceUpdated
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceLifeCycleEvent,)
    defaultValues = {
        "eventType": "protocolDeviceLifeCycleEvent",
        "event": "protocol device updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device updated event",
        "classDescription": "class contained all basic information/functinality of a protocol device updated event"
    }