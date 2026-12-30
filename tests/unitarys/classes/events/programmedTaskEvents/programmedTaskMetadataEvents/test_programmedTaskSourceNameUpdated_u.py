"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskMetadataEvents.programmedTaskSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskSourceNameUpdated
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "programmedTaskMetadataEvent",
        "event": "programmed task source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task source name updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task source name updated event"
    }
