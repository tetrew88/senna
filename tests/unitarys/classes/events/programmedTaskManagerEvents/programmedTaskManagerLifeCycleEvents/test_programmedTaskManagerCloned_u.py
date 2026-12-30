"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerCloned import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskManagerCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ProgrammedTaskManagerCloned
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "programmedTaskManagerLifeCycleEvent",
        "event": "programmed task manager cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager cloned event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager cloned event"
    }
