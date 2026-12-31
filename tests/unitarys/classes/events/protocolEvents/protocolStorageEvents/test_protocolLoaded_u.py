"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStorageEvents.protocolLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolLoaded
    target = ProtocolTarget()
    mothers = (ProtocolStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "protocolStorageEvent",
        "event": "protocol loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol loaded event",
        "classDescription": "class contained all basic information/functinality of a protocol loaded event"
    }