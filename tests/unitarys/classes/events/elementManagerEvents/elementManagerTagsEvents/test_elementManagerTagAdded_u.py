"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerTagsEvents.elementManagerTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerTagAdded
    target = ElementManagerTarget()
    mothers = (ElementManagerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "elementManagerTagsEvent",
        "event": "element manager tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager tag added event",
        "classDescription": "class contained all basic information/functinality of an element manager tag added event"
    }