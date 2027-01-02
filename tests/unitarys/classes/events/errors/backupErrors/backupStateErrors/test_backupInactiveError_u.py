"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupInactiveError
    target = BackupTarget()
    mothers = (BackupStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "backupStateError",
        "event": "backup inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of backup inactive error",
        "classDescription": "class contained all basic information/functinality of a backup inactive error"
    }
