"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupOperationErrors.backupOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupOperationError
    target = BackupTarget()
    mothers = (BackupOperationEvent, BackupError)
    defaultValues = {
        "backupAction": "",
        "eventType": "backupOperationError",
        "event": "backup operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup operation error",
        "classDescription": "class contained all basic information/functinality of all backup operation error of the core"
    }
