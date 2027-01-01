"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationComparisonErrors.failedCheckNotificationDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckNotificationDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNotificationDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckNotificationDiff
    target = NotificationTarget()
    mothers = (NotificationComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "notificationComparisonError",
        "event": "failed check notification diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check notification diff error",
        "classDescription": "class contained all basic information/functinality of a failed check notification diff error"
    }
