"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentTagsEvent
    target = SystemComponentTarget()
    mothers = (ClassTagsEvent, SystemComponentEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "systemComponentTagsEvent",
        "event": "system component tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component tags event",
        "classDescription": "class contained all basic information/functinality of a system component tags event"
    }
