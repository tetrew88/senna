"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStorageEvents.protocolSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolSaved
    target = ProtocolTarget()
    mothers = (ProtocolStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "protocolStorageEvent",
        "event": "protocol saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol saved event",
        "classDescription": "class contained all basic information/functinality of a protocol saved event"
    }