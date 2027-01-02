"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personTagsEvents.personTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonTagsEvent
    target = PersonTarget()
    mothers = (ClassTagsEvent, PersonEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "personTagsEvent",
        "event": "person tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person tags event",
        "classDescription": "class contained all basic information/functinality of a person tags event"
    }
