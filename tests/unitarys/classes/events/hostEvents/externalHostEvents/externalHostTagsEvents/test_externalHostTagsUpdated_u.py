"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostTagsEvents.externalHostTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostTagsUpdated
    target = ExternalHostTarget()
    mothers = (HostTagsUpdated, ExternalHostTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "externalHostTagsEvent",
        "event": "external host tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host tags updated event",
        "classDescription": "class contained all basic information/functinality of an external host tags updated event"
    }
