"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personTagsEvents.personTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_personTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonTagAdded
    target = PersonTarget()
    mothers = (PersonTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "personTagsEvent",
        "event": "person tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person tag added event",
        "classDescription": "class contained all basic information/functinality of a person tag added event"
    }
