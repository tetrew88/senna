"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedResetBackupTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetBackupTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetBackupTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetBackupTimeToLive
    target = BackupTarget()
    mothers = (BackupLifeCycleError,)
    defaultValues = {
        "eventType": "backupLifeCycleError",
        "event": "failed reset backup time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset backup time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset backup time to live error"
    }
