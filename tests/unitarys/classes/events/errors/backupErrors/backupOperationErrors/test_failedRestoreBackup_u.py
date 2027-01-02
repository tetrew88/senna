"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupOperationErrors.failedRestoreBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRestoreBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRestoreBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRestoreBackup
    target = BackupTarget()
    mothers = (BackupOperationError,)
    defaultValues = {
        "backupAction": "restore",
        "eventType": "backupOperationError",
        "event": "failed restore backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed restore backup error",
        "classDescription": "class contained all basic information/functinality of a failed restore backup error"
    }
