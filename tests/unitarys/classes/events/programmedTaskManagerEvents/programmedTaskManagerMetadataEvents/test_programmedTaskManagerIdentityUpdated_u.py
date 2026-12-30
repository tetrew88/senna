"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerMetadataEvents.programmedTaskManagerIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerIdentityUpdated
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "programmedTaskManagerMetadataEvent",
        "event": "programmed task manager identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager identity updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager identity updated event"
    }
