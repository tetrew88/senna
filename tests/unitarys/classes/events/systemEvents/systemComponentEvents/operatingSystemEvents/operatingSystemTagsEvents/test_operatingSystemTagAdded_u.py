"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemTagAdded
    target = OperatingSystemTarget()
    mothers = (SystemComponentTagAdded, OperatingSystemTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "operatingSystemTagsEvent",
        "event": "operating system tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system tag added event",
        "classDescription": "class contained all basic information/functinality of an operating system tag added event"
    }
