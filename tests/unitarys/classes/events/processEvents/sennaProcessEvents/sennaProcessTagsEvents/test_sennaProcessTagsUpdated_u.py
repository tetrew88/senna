"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessTagsEvents.sennaProcessTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessTagsUpdated
    target = SennaProcessTarget()
    mothers = (ProcessTagsUpdated, SennaProcessTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "sennaProcessTagsEvent",
        "event": "senna process tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process tags updated event",
        "classDescription": "class contained all basic information/functinality of a senna process tags updated event"
    }
