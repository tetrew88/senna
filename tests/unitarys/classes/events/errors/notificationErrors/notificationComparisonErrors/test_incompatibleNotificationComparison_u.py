"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationComparisonErrors.incompatibleNotificationComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleNotificationComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleNotificationComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleNotificationComparison
    target = NotificationTarget()
    mothers = (NotificationComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "notificationComparisonError",
        "event": "incompatible notification comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible notification comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible notification comparison error"
    }
