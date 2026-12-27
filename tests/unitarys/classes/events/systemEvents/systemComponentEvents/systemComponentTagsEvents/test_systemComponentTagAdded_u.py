"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentTagAdded
    target = SystemComponentTarget()
    mothers = (SystemComponentTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "systemComponentTagsEvent",
        "event": "system component tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component tag added event",
        "classDescription": "class contained all basic information/functinality of a system component tag added event"
    }
