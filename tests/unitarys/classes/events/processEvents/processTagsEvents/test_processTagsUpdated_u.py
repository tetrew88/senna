"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processTagsEvents.processTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessTagsUpdated
    target = ProcessTarget()
    mothers = (ProcessTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "processTagsEvent",
        "event": "process tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process tags updated event",
        "classDescription": "class contained all basic information/functinality of a process tags updated event"
    }
