"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_classTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassTagsUpdated
    target = MainClassTarget()
    mothers = (ClassTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "classTagsEvent",
        "event": "class tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class tags updated event",
        "classDescription": "class contained all basic information/functinality of a class tags updated event"
    }
