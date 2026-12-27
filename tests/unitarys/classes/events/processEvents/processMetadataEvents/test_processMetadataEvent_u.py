"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processMetadataEvents.processMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMetadataEvent
    target = ProcessTarget()
    mothers = (ClassMetadataEvent, ProcessEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "processMetadataEvent",
        "event": "process metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process metadata event",
        "classDescription": "class contained all basic information/functinality of a process metadata event"
    }
