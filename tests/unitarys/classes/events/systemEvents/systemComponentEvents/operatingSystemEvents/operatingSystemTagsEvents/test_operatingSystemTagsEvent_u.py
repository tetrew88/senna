"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemTagsEvent
    target = OperatingSystemTarget()
    mothers = (SystemComponentTagsEvent, OperatingSystemEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "operatingSystemTagsEvent",
        "event": "operating system tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system tags event",
        "classDescription": "class contained all basic information/functinality of an operating system tags event"
    }
