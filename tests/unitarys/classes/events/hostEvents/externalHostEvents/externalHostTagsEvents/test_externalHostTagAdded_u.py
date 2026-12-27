"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostTagsEvents.externalHostTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostTagAdded
    target = ExternalHostTarget()
    mothers = (HostTagAdded, ExternalHostTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "externalHostTagsEvent",
        "event": "external host tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host tag added event",
        "classDescription": "class contained all basic information/functinality of an external host tag added event"
    }
