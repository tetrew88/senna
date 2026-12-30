"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerMetadataEvents.programmedTaskManagerMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerMetadataEvent
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassMetadataEvent, ProgrammedTaskManagerEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "programmedTaskManagerMetadataEvent",
        "event": "programmed task manager metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager metadata event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager metadata event"
    }
