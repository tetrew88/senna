"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationTimeToLiveResetted
    target = ApplicationTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ApplicationTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "applicationLifeCycleEvent",
        "event": "application time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application time to live resetted event",
        "classDescription": "class contained all basic information/functinality of an application time to live resetted event"
    }
