"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessTagsEvents.sennaProcessTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessTagAdded
    target = SennaProcessTarget()
    mothers = (ProcessTagAdded, SennaProcessTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "sennaProcessTagsEvent",
        "event": "senna process tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process tag added event",
        "classDescription": "class contained all basic information/functinality of a senna process tag added event"
    }
