"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemComponentRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentRemoved
    target = SystemTarget()
    mothers = (SystemMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "systemComponents",
        "eventType": "systemMetadataEvent",
        "event": "component removed from the system",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component removed event",
        "classDescription": "class contained all basic information/functinality of a system component removed event"
    }
