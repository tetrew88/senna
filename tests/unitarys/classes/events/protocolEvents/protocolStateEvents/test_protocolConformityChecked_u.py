"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolConformityChecked
    target = ProtocolTarget()
    mothers = (ProtocolStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolStateEvent",
        "event": "protocol conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol conformity checked event",
        "classDescription": "class contained all basic information/functinality of a protocol conformity checked event"
    }