"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskMetadataEvents.programmedTaskExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskExtraDataUpdated
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "programmedTaskMetadataEvent",
        "event": "programmed task extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task extra data updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task extra data updated event"
    }
