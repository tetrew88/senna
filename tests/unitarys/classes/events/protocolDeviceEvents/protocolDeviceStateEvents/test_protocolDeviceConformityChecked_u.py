"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceConformityChecked
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolDeviceStateEvent",
        "event": "protocol device conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device conformity checked event",
        "classDescription": "class contained all basic information/functinality of a protocol device conformity checked event"
    }