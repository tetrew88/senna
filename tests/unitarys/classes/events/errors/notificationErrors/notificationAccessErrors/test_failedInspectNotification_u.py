"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAccessErrors.failedInspectNotification import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectNotification_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectNotification

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectNotification
    target = NotificationTarget()
    mothers = (NotificationAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "notificationAccessError",
        "event": "failed inspect notification",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect notification error",
        "classDescription": "class contained all basic information/functinality of a failed inspect notification error"
    }
