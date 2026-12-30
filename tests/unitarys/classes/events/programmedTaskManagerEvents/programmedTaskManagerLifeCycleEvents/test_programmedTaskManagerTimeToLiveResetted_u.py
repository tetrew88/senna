"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerTimeToLiveResetted
    target = ProgrammedTaskManagerTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ProgrammedTaskManagerTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "programmedTaskManagerLifeCycleEvent",
        "event": "programmed task manager time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager time to live resetted event"
    }
