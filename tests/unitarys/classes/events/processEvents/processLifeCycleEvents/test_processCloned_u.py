"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processCloned import *
from tests.commons.commonOperationTests_u import *

class Test_processCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ProcessCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ProcessCloned
    target = ProcessTarget()
    mothers = (ProcessLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "processLifeCycleEvent",
        "event": "process cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process cloned event",
        "classDescription": "class contained all basic information/functinality of a process cloned event"
    }
