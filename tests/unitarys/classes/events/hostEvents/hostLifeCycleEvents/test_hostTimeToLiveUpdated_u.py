"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostTimeToLiveUpdated
    target = HostTarget()
    mothers = (HostLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "hostLifeCycleEvent",
        "event": "host time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host time to live updated event",
        "classDescription": "class contained all basic information/functinality of a host time to live updated event"
    }
