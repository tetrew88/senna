"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_classTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassTagRemoved
    target = MainClassTarget()
    mothers = (ClassTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "classTagsEvent",
        "event": "class tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class tag removed event",
        "classDescription": "class contained all basic information/functinality of a class tag removed event"
    }
