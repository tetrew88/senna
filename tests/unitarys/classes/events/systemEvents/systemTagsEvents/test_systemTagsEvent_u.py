"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemTagsEvent
    target = SystemTarget()
    mothers = (ClassTagsEvent, SystemEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "systemTagsEvent",
        "event": "system tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system tags event",
        "classDescription": "class contained all basic information/functinality of a system tags event"
    }
