"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAccessErrors.failedCheckNotificationChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckNotificationChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNotificationChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckNotificationChecksum
    target = NotificationTarget()
    mothers = (NotificationAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "notificationAccessError",
        "event": "failed check notification checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check notification checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check notification checksum error"
    }
