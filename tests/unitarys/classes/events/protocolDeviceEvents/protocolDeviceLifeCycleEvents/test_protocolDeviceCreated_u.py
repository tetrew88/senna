"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceCreated
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceLifeCycleEvent,)
    defaultValues = {
        "eventType": "protocolDeviceLifeCycleEvent",
        "event": "protocol device created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device created event",
        "classDescription": "class contained all basic information/functinality of a protocol device created event"
    }