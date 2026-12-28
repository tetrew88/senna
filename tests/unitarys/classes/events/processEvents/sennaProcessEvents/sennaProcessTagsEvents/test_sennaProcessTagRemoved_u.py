"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessTagsEvents.sennaProcessTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessTagRemoved
    target = SennaProcessTarget()
    mothers = (ProcessTagRemoved, SennaProcessTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "sennaProcessTagsEvent",
        "event": "senna process tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process tag removed event",
        "classDescription": "class contained all basic information/functinality of a senna process tag removed event"
    }
