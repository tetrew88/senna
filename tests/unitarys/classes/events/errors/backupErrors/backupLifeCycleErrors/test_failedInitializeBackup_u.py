"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedInitializeBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeBackup
    target = BackupTarget()
    mothers = (BackupLifeCycleError,)
    defaultValues = {
        "eventType": "backupLifeCycleError",
        "event": "failed initialize backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize backup error",
        "classDescription": "class contained all basic information/functinality of a failed initialize backup error"
    }
