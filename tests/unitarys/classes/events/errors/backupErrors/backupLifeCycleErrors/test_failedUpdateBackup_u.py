"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedUpdateBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBackup
    target = BackupTarget()
    mothers = (BackupLifeCycleError,)
    defaultValues = {
        "eventType": "backupLifeCycleError",
        "event": "failed update backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update backup error",
        "classDescription": "class contained all basic information/functinality of a failed update backup error"
    }
