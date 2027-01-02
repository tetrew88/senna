"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessTagsEvents.personAccessTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessTagsUpdated
    target = PersonAccessTarget()
    mothers = (PersonAccessTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "personAccessTagsEvent",
        "event": "person access tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access tags updated event",
        "classDescription": "class contained all basic information/functinality of a person access tags updated event"
    }
