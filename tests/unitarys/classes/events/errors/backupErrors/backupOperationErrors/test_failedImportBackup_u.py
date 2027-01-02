"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupOperationErrors.failedImportBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedImportBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedImportBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedImportBackup
    target = BackupTarget()
    mothers = (BackupOperationError,)
    defaultValues = {
        "backupAction": "import",
        "eventType": "backupOperationError",
        "event": "failed import backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed import backup error",
        "classDescription": "class contained all basic information/functinality of a failed import backup error"
    }
