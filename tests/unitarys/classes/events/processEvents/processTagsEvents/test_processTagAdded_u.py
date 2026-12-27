"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processTagsEvents.processTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_processTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessTagAdded
    target = ProcessTarget()
    mothers = (ProcessTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "processTagsEvent",
        "event": "process tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process tag added event",
        "classDescription": "class contained all basic information/functinality of a process tag added event"
    }
