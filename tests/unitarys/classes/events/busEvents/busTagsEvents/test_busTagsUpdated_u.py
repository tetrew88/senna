"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busTagsEvents.busTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_busTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusTagsUpdated
    target = BusTarget()
    mothers = (BusTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "busTagsEvent",
        "event": "bus tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus tags updated event",
        "classDescription": "class contained all basic information/functinality of a bus tags updated event"
    }
