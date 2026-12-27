"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostTimeToLiveResetted
    target = HostTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (HostTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "hostLifeCycleEvent",
        "event": "host time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a host time to live resetted event"
    }
