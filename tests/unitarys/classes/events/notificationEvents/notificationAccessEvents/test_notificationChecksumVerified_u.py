"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationAccessEvents.notificationChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_notificationChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the NotificationChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = NotificationChecksumVerified
    target = NotificationTarget()
    mothers = (NotificationAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "notificationAccessEvent",
        "event": "notification checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification checksum verified event",
        "classDescription": "class contained all basic information/functinality of a notification checksum verified event"
    }
