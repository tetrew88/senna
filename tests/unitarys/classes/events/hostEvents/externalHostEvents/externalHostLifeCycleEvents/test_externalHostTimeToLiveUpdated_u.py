"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostTimeToLiveUpdated
    target = ExternalHostTarget()
    mothers = (HostTimeToLiveUpdated, ExternalHostLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "externalHostLifeCycleEvent",
        "event": "external host time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host time to live updated event",
        "classDescription": "class contained all basic information/functinality of an external host time to live updated event"
    }
