"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemTagsUpdated
    target = OperatingSystemTarget()
    mothers = (SystemComponentTagsUpdated, OperatingSystemTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "operatingSystemTagsEvent",
        "event": "operating system tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system tags updated event",
        "classDescription": "class contained all basic information/functinality of an operating system tags updated event"
    }
