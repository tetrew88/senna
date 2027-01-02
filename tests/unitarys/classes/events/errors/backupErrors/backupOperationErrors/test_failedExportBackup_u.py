"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupOperationErrors.failedExportBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedExportBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedExportBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedExportBackup
    target = BackupTarget()
    mothers = (BackupOperationError,)
    defaultValues = {
        "backupAction": "export",
        "eventType": "backupOperationError",
        "event": "failed export backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed export backup error",
        "classDescription": "class contained all basic information/functinality of a failed export backup error"
    }
