"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processTagsEvents.processTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_processTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessTagRemoved
    target = ProcessTarget()
    mothers = (ProcessTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "processTagsEvent",
        "event": "process tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process tag removed event",
        "classDescription": "class contained all basic information/functinality of a process tag removed event"
    }
