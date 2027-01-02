"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedCreateBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateBackup
    target = BackupTarget()
    mothers = (BackupLifeCycleError,)
    defaultValues = {
        "eventType": "backupLifeCycleError",
        "event": "failed create backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create backup error",
        "classDescription": "class contained all basic information/functinality of a failed create backup error"
    }
