"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessTagsEvents.sennaProcessTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessTagsEvent
    target = SennaProcessTarget()
    mothers = (ProcessTagsEvent, SennaProcessEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "sennaProcessTagsEvent",
        "event": "senna process tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process tags event",
        "classDescription": "class contained all basic information/functinality of a senna process tags event"
    }
