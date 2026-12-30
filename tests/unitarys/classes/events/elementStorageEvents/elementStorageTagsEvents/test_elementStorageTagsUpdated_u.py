"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageTagsEvents.elementStorageTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageTagsUpdated
    target = ElementStorageTarget()
    mothers = (ElementStorageTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "elementStorageTagsEvent",
        "event": "element storage tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage tags updated event",
        "classDescription": "class contained all basic information/functinality of an element storage tags updated event"
    }