"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostTagsEvents.externalHostTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostTagsEvent
    target = ExternalHostTarget()
    mothers = (HostTagsEvent, ExternalHostEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "externalHostTagsEvent",
        "event": "external host tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host tags event",
        "classDescription": "class contained all basic information/functinality of an external host tags event"
    }
