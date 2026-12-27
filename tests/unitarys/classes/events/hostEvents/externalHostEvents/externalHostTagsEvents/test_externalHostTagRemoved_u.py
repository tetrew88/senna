"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostTagsEvents.externalHostTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostTagRemoved
    target = ExternalHostTarget()
    mothers = (HostTagRemoved, ExternalHostTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "externalHostTagsEvent",
        "event": "external host tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host tag removed event",
        "classDescription": "class contained all basic information/functinality of an external host tag removed event"
    }
