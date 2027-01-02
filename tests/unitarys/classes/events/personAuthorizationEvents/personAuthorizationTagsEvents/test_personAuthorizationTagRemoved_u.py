"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationTagsEvents.personAuthorizationTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationTagRemoved
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "personAuthorizationTagsEvent",
        "event": "person authorization tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization tag removed event",
        "classDescription": "class contained all basic information/functinality of a person authorization tag removed event"
    }
