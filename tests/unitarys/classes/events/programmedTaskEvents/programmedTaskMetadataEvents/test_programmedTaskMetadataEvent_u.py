"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskMetadataEvents.programmedTaskMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMetadataEvent
    target = ProgrammedTaskTarget()
    mothers = (ClassMetadataEvent, ProgrammedTaskEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "programmedTaskMetadataEvent",
        "event": "programmed task metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task metadata event",
        "classDescription": "class contained all basic information/functinality of a programmed task metadata event"
    }
