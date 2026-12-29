"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorAccessEvents.userMonitorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_userMonitorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = UserMonitorChecksumVerified
    target = UserMonitorTarget()
    mothers = (MonitorChecksumVerified, UserMonitorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "userMonitorAccessEvent",
        "event": "user monitor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor checksum verified event",
        "classDescription": "class contained all basic information/functinality of a user monitor checksum verified event"
    }
