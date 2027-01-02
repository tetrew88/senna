"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceTagsEvents.personPreferenceTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceTagsEvent
    target = PersonPreferenceTarget()
    mothers = (ClassTagsEvent, PersonPreferenceEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "personPreferenceTagsEvent",
        "event": "person preference tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference tags event",
        "classDescription": "class contained all basic information/functinality of a person preference tags event"
    }
