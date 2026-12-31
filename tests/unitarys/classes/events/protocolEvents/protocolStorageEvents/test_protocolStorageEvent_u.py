"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStorageEvents.protocolStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolStorageEvent
    target = ProtocolTarget()
    mothers = (ClassStorageEvent, ProtocolEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "protocolStorageEvent",
        "event": "protocol storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol storage event",
        "classDescription": "class contained all basic information/functinality of a protocol storage event"
    }