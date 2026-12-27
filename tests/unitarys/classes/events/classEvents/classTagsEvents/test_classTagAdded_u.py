"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_classTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassTagAdded
    target = MainClassTarget()
    mothers = (ClassTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "classTagsEvent",
        "event": "class tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class tag added event",
        "classDescription": "class contained all basic information/functinality of a class tag added event"
    }
