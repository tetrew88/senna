"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemComponentAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentAdded
    target = SystemTarget()
    mothers = (SystemMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "systemComponents",
        "eventType": "systemMetadataEvent",
        "event": "component added to the system",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component added event",
        "classDescription": "class contained all basic information/functinality of a system component added event"
    }
