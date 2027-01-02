"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedChangeBackupPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeBackupPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeBackupPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeBackupPriority
    target = BackupTarget()
    mothers = (BackupStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "backupStateError",
        "event": "failed change backup priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change backup priority error",
        "classDescription": "class contained all basic information/functinality of a failed change backup priority error"
    }
