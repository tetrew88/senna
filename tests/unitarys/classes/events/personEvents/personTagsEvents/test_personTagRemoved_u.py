"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personTagsEvents.personTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_personTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonTagRemoved
    target = PersonTarget()
    mothers = (PersonTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "personTagsEvent",
        "event": "person tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person tag removed event",
        "classDescription": "class contained all basic information/functinality of a person tag removed event"
    }
