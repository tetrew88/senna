"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostMetadataEvents.hostMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostMetadataEvent
    target = HostTarget()
    mothers = (ClassMetadataEvent, HostEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "hostMetadataEvent",
        "event": "host metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host metadata event",
        "classDescription": "class contained all basic information/functinality of a host metadata event"
    }
