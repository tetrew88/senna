"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceTagsEvents.personPreferenceTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceTagAdded
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "personPreferenceTagsEvent",
        "event": "person preference tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference tag added event",
        "classDescription": "class contained all basic information/functinality of a person preference tag added event"
    }
