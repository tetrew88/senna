"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationTagsEvents.personAuthorizationTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationTagsEvent
    target = PersonAuthorizationTarget()
    mothers = (ClassTagsEvent, PersonAuthorizationEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "personAuthorizationTagsEvent",
        "event": "person authorization tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization tags event",
        "classDescription": "class contained all basic information/functinality of a person authorization tags event"
    }
