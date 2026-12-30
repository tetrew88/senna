"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerMetadataEvents.programmedTaskManagerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerSourceNameUpdated
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "programmedTaskManagerMetadataEvent",
        "event": "programmed task manager source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager source name updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager source name updated event"
    }
