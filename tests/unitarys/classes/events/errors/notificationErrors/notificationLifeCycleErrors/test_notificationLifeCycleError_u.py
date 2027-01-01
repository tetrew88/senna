"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.notificationLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationLifeCycleError
    target = NotificationTarget()
    mothers = (ClassLifeCycleError, NotificationError)
    defaultValues = {
        "eventType": "notificationLifeCycleError",
        "event": "notification life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of notification life cycle error",
        "classDescription": "class contained all basic information/functinality of all notification life cycle error of the core"
    }
