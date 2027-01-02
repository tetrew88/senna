"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAccessErrors.invalidBackupChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidBackupChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidBackupChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidBackupChecksum
    target = BackupTarget()
    mothers = (BackupAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "backupAccessError",
        "event": "invalid backup checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid backup checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid backup checksum error"
    }
