"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerMetadataEvents.programmedTaskManagerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerDescriptionUpdated
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "programmedTaskManagerMetadataEvent",
        "event": "programmed task manager description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager description updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager description updated event"
    }
