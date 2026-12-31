"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStorageEvents.protocolUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolUnregistered
    target = ProtocolTarget()
    mothers = (ProtocolStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "protocolStorageEvent",
        "event": "protocol unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol unregistered event",
        "classDescription": "class contained all basic information/functinality of a protocol unregistered event"
    }