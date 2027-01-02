"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupPriorityError
    target = BackupTarget()
    mothers = (BackupStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "backupStateError",
        "event": "backup priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of backup priority error",
        "classDescription": "class contained all basic information/functinality of a backup priority error"
    }
