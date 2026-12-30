"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskTimeToLiveUpdated
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "programmedTaskLifeCycleEvent",
        "event": "programmed task time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task time to live updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task time to live updated event"
    }
