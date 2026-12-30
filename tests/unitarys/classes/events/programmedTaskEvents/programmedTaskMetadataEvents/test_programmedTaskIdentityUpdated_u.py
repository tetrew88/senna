"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskMetadataEvents.programmedTaskIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskIdentityUpdated
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "programmedTaskMetadataEvent",
        "event": "programmed task identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task identity updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task identity updated event"
    }
