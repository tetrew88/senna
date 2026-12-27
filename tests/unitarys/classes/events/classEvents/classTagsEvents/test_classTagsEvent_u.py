"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_classTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassTagsEvent
    target = MainClassTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "classTagsEvent",
        "event": "class tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class tags event",
        "classDescription": "class contained all basic information/functinality of a class tags event"
    }
