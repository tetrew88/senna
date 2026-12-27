"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemTagsUpdated
    target = SystemTarget()
    mothers = (SystemTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "systemTagsEvent",
        "event": "system tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system tags updated event",
        "classDescription": "class contained all basic information/functinality of a system tags updated event"
    }
