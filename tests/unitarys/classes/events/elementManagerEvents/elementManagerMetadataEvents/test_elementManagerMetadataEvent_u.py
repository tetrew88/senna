"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerMetadataEvents.elementManagerMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerMetadataEvent
    target = ElementManagerTarget()
    mothers = (ClassMetadataEvent, ElementManagerEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "elementManagerMetadataEvent",
        "event": "element manager metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager metadata event",
        "classDescription": "class contained all basic information/functinality of an element manager metadata event"
    }