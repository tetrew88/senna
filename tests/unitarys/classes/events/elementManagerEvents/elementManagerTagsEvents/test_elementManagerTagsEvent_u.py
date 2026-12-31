"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerTagsEvents.elementManagerTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerTagsEvent
    target = ElementManagerTarget()
    mothers = (ClassTagsEvent, ElementManagerEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "elementManagerTagsEvent",
        "event": "element manager tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager tags event",
        "classDescription": "class contained all basic information/functinality of an element manager tags event"
    }