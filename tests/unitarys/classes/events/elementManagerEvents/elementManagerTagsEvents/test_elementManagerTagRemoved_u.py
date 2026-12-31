"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerTagsEvents.elementManagerTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerTagRemoved
    target = ElementManagerTarget()
    mothers = (ElementManagerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "elementManagerTagsEvent",
        "event": "element manager tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager tag removed event",
        "classDescription": "class contained all basic information/functinality of an element manager tag removed event"
    }