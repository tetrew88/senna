"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationComparisonErrors.notificationComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_notificationComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the NotificationComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = NotificationComparisonError
    target = NotificationTarget()
    mothers = (ClassComparisonError, NotificationError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "notificationComparisonError",
        "event": "notification comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of notification comparison error",
        "classDescription": "class contained all basic information/functinality of all notification comparison error of the core"
    }
