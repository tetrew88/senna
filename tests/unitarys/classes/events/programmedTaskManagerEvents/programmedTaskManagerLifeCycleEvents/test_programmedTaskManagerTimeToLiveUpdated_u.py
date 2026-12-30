"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerTimeToLiveUpdated
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "programmedTaskManagerLifeCycleEvent",
        "event": "programmed task manager time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager time to live updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager time to live updated event"
    }
