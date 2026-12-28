"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationTimeToLiveUpdated
    target = ApplicationTarget()
    mothers = (ApplicationLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "applicationLifeCycleEvent",
        "event": "application time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application time to live updated event",
        "classDescription": "class contained all basic information/functinality of an application time to live updated event"
    }
