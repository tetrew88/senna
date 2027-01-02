"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupActiveError
    target = BackupTarget()
    mothers = (BackupStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "backupStateError",
        "event": "backup active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of backup active error",
        "classDescription": "class contained all basic information/functinality of a backup active error"
    }
