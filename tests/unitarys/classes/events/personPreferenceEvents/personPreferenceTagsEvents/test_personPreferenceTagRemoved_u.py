"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceTagsEvents.personPreferenceTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceTagRemoved
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "personPreferenceTagsEvent",
        "event": "person preference tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference tag removed event",
        "classDescription": "class contained all basic information/functinality of a person preference tag removed event"
    }
