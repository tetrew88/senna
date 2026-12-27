"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemTagRemoved
    target = SystemTarget()
    mothers = (SystemTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "systemTagsEvent",
        "event": "system tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system tag removed event",
        "classDescription": "class contained all basic information/functinality of a system tag removed event"
    }
