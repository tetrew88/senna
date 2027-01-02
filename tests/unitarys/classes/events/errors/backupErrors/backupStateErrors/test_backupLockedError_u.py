"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupLockedError
    target = BackupTarget()
    mothers = (BackupStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "backupStateError",
        "event": "backup locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of backup locked error",
        "classDescription": "class contained all basic information/functinality of a backup locked error"
    }
