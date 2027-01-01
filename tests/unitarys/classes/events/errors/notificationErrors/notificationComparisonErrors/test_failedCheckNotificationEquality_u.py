"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationComparisonErrors.failedCheckNotificationEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckNotificationEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNotificationEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckNotificationEquality
    target = NotificationTarget()
    mothers = (NotificationComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "notificationComparisonError",
        "event": "failed check notification equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check notification equality error",
        "classDescription": "class contained all basic information/functinality of a failed check notification equality error"
    }
