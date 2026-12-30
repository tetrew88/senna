"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskTimeToLiveResetted
    target = ProgrammedTaskTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ProgrammedTaskTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "programmedTaskLifeCycleEvent",
        "event": "programmed task time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a programmed task time to live resetted event"
    }
