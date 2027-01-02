"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAccessErrors.failedCheckBackupChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBackupChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBackupChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBackupChecksum
    target = BackupTarget()
    mothers = (BackupAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "backupAccessError",
        "event": "failed check backup checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check backup checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check backup checksum error"
    }
