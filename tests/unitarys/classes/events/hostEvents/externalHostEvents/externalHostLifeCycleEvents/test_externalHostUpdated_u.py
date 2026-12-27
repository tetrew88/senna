"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostUpdated
    target = ExternalHostTarget()
    mothers = (HostUpdated, ExternalHostLifeCycleEvent)
    defaultValues = {
        "eventType": "externalHostLifeCycleEvent",
        "event": "external host updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host updated event",
        "classDescription": "class contained all basic information/functinality of an external host updated event"
    }
