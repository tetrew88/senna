"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStorageEvents.protocolRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolRegistered
    target = ProtocolTarget()
    mothers = (ProtocolStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "protocolStorageEvent",
        "event": "protocol registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol registered event",
        "classDescription": "class contained all basic information/functinality of a protocol registered event"
    }