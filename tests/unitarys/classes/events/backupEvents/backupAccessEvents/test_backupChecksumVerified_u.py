"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupAccessEvents.backupChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_backupChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the BackupChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = BackupChecksumVerified
    target = BackupTarget()
    mothers = (BackupAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "backupAccessEvent",
        "event": "backup checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup checksum verified event",
        "classDescription": "class contained all basic information/functinality of a backup checksum verified event"
    }
