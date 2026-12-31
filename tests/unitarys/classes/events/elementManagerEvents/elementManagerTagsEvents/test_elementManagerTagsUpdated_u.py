"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerTagsEvents.elementManagerTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerTagsUpdated
    target = ElementManagerTarget()
    mothers = (ElementManagerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "elementManagerTagsEvent",
        "event": "element manager tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager tags updated event",
        "classDescription": "class contained all basic information/functinality of an element manager tags updated event"
    }