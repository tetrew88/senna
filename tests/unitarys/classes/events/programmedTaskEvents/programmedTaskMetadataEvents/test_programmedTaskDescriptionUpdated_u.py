"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskMetadataEvents.programmedTaskDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskDescriptionUpdated
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "programmedTaskMetadataEvent",
        "event": "programmed task description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task description updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task description updated event"
    }
