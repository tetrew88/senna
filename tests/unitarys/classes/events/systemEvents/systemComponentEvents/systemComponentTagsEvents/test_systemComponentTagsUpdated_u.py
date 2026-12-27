"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentTagsUpdated
    target = SystemComponentTarget()
    mothers = (SystemComponentTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "systemComponentTagsEvent",
        "event": "system component tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component tags updated event",
        "classDescription": "class contained all basic information/functinality of a system component tags updated event"
    }
