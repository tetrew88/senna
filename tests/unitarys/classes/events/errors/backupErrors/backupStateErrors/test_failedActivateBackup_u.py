"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedActivateBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateBackup
    target = BackupTarget()
    mothers = (BackupStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "backupStateError",
        "event": "failed activate backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate backup error",
        "classDescription": "class contained all basic information/functinality of a failed activate backup error"
    }
