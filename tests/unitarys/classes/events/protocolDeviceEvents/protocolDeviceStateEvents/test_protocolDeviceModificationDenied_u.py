"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceModificationDenied
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "protocolDeviceStateEvent",
        "event": "protocol device modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of protocol device modification denied event",
        "classDescription": "class contained all basic information/functinality of a protocol device modification denied event"
    }