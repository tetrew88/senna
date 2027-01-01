"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAccessErrors.invalidNotificationChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidNotificationChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidNotificationChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidNotificationChecksum
    target = NotificationTarget()
    mothers = (NotificationAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "notificationAccessError",
        "event": "invalid notification checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid notification checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid notification checksum error"
    }
