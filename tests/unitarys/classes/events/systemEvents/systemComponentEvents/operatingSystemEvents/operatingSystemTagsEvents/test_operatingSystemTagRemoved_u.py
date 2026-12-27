"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemTagRemoved
    target = OperatingSystemTarget()
    mothers = (SystemComponentTagRemoved, OperatingSystemTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "operatingSystemTagsEvent",
        "event": "operating system tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system tag removed event",
        "classDescription": "class contained all basic information/functinality of an operating system tag removed event"
    }
