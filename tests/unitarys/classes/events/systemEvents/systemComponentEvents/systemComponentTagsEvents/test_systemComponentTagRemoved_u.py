"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentTagRemoved
    target = SystemComponentTarget()
    mothers = (SystemComponentTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "systemComponentTagsEvent",
        "event": "system component tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component tag removed event",
        "classDescription": "class contained all basic information/functinality of a system component tag removed event"
    }
