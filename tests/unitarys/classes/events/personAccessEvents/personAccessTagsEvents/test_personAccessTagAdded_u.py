"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessTagsEvents.personAccessTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessTagAdded
    target = PersonAccessTarget()
    mothers = (PersonAccessTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "personAccessTagsEvent",
        "event": "person access tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access tag added event",
        "classDescription": "class contained all basic information/functinality of a person access tag added event"
    }
