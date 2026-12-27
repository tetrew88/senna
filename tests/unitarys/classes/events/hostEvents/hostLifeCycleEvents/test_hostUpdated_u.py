"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostUpdated
    target = HostTarget()
    mothers = (HostLifeCycleEvent,)
    defaultValues = {
        "eventType": "hostLifeCycleEvent",
        "event": "host updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host updated event",
        "classDescription": "class contained all basic information/functinality of a host updated event"
    }
