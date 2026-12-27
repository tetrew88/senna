"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostCreated
    target = HostTarget()
    mothers = (HostLifeCycleEvent,)
    defaultValues = {
        "eventType": "hostLifeCycleEvent",
        "event": "host created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host created event",
        "classDescription": "class contained all basic information/functinality of a host created event"
    }
