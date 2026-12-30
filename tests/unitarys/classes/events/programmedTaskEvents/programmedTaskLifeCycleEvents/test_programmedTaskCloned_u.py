"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskCloned import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ProgrammedTaskCloned
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "programmedTaskLifeCycleEvent",
        "event": "programmed task cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task cloned event",
        "classDescription": "class contained all basic information/functinality of a programmed task cloned event"
    }
