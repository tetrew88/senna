"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationTagsEvents.personAuthorizationTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationTagAdded
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "personAuthorizationTagsEvent",
        "event": "person authorization tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization tag added event",
        "classDescription": "class contained all basic information/functinality of a person authorization tag added event"
    }
