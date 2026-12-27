"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostCreated
    target = ExternalHostTarget()
    mothers = (HostCreated, ExternalHostLifeCycleEvent)
    defaultValues = {
        "eventType": "externalHostLifeCycleEvent",
        "event": "external host created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host created event",
        "classDescription": "class contained all basic information/functinality of an external host created event"
    }
