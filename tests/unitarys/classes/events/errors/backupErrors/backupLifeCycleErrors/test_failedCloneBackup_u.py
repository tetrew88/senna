"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedCloneBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneBackup
    target = BackupTarget()
    mothers = (BackupLifeCycleError,)
    defaultValues = {
        "eventType": "backupLifeCycleError",
        "event": "failed clone backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone backup error",
        "classDescription": "class contained all basic information/functinality of a failed clone backup error"
    }
