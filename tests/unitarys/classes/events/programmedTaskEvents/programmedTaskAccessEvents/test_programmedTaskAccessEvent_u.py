"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskAccessEvents.programmedTaskAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskAccessEvent
    target = ProgrammedTaskTarget()
    mothers = (ClassAccessEvent, ProgrammedTaskEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "programmedTaskAccessEvent",
        "event": "programmed task access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task access event",
        "classDescription": "class contained all basic information/functinality of a programmed task access event"
    }
