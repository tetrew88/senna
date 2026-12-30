"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageTagsEvents.elementStorageTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageTagRemoved
    target = ElementStorageTarget()
    mothers = (ElementStorageTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "elementStorageTagsEvent",
        "event": "element storage tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage tag removed event",
        "classDescription": "class contained all basic information/functinality of an element storage tag removed event"
    }