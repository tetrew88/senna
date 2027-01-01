"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationLifeCycleEvents.notificationTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationTimeToLiveResetted
    target = NotificationTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (NotificationTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "notificationLifeCycleEvent",
        "event": "notification time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a notification time to live resetted event"
    }
