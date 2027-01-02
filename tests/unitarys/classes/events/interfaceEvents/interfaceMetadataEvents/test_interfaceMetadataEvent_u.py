"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceMetadataEvents.interfaceMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceMetadataEvent
    target = InterfaceTarget()
    mothers = (ClassMetadataEvent, InterfaceEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "interfaceMetadataEvent",
        "event": "interface metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface metadata event",
        "classDescription": "class contained all basic information/functinality of an interface metadata event"
    }
