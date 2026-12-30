"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerMetadataEvents.programmedTaskManagerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerExtraDataUpdated
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "programmedTaskManagerMetadataEvent",
        "event": "programmed task manager extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager extra data updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager extra data updated event"
    }
