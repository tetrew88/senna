"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageTagsEvents.elementStorageTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageTagAdded
    target = ElementStorageTarget()
    mothers = (ElementStorageTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "elementStorageTagsEvent",
        "event": "element storage tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage tag added event",
        "classDescription": "class contained all basic information/functinality of an element storage tag added event"
    }