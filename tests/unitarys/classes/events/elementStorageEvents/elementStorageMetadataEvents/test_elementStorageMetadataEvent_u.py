"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageMetadataEvents.elementStorageMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageMetadataEvent
    target = ElementStorageTarget()
    mothers = (ClassMetadataEvent, ElementStorageEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "elementStorageMetadataEvent",
        "event": "element storage metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage metadata event",
        "classDescription": "class contained all basic information/functinality of an element storage metadata event"
    }