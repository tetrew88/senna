"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageTagsEvents.elementStorageTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageTagsEvent
    target = ElementStorageTarget()
    mothers = (ClassTagsEvent, ElementStorageEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "elementStorageTagsEvent",
        "event": "element storage tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage tags event",
        "classDescription": "class contained all basic information/functinality of an element storage tags event"
    }