"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processTagsEvents.processTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessTagsEvent
    target = ProcessTarget()
    mothers = (ClassTagsEvent, ProcessEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "processTagsEvent",
        "event": "process tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process tags event",
        "classDescription": "class contained all basic information/functinality of a process tags event"
    }
