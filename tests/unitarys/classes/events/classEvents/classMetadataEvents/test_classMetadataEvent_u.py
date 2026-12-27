"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_classMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassMetadataEvent
    target = MainClassTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "classMetadataEvent",
        "event": "class metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class metadata event",
        "classDescription": "class contained all basic information/functinality of a class metadata event"
    }
