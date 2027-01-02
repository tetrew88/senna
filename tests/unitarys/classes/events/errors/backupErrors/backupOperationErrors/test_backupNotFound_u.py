"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupOperationErrors.backupNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupNotFound
    target = BackupTarget()
    mothers = (BackupOperationError,)
    defaultValues = {
        "backupAction": "search",
        "eventType": "backupOperationError",
        "event": "backup not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of backup not found error",
        "classDescription": "class contained all basic information/functinality of a backup not found error"
    }
