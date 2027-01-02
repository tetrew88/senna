"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedUpdateBackupTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBackupTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBackupTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBackupTimeToLive
    target = BackupTarget()
    mothers = (BackupLifeCycleError,)
    defaultValues = {
        "eventType": "backupLifeCycleError",
        "event": "failed update backup time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update backup time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update backup time to live error"
    }
