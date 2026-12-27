"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostTimeToLiveResetted
    target = ExternalHostTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (HostTimeToLiveResetted, ExternalHostTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "externalHostLifeCycleEvent",
        "event": "external host time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host time to live resetted event",
        "classDescription": "class contained all basic information/functinality of an external host time to live resetted event"
    }
