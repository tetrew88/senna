"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personTagsEvents.personTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonTagsUpdated
    target = PersonTarget()
    mothers = (PersonTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "personTagsEvent",
        "event": "person tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person tags updated event",
        "classDescription": "class contained all basic information/functinality of a person tags updated event"
    }
