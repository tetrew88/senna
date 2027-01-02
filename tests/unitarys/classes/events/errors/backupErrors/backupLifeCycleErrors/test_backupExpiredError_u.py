"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.backupExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupExpiredError
    target = BackupTarget()
    mothers = (BackupLifeCycleError,)
    defaultValues = {
        "eventType": "backupLifeCycleError",
        "event": "backup expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of backup expired error",
        "classDescription": "class contained all basic information/functinality of a backup expired error"
    }
