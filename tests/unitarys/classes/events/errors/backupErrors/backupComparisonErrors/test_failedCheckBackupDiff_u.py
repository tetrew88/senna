"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupComparisonErrors.failedCheckBackupDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckBackupDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBackupDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckBackupDiff
    target = BackupTarget()
    mothers = (BackupComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "backupComparisonError",
        "event": "failed check backup diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check backup diff error",
        "classDescription": "class contained all basic information/functinality of a failed check backup diff error"
    }
