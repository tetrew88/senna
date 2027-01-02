"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceTagsEvents.personPreferenceTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceTagsUpdated
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "personPreferenceTagsEvent",
        "event": "person preference tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference tags updated event",
        "classDescription": "class contained all basic information/functinality of a person preference tags updated event"
    }
