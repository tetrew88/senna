"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupReadOnlyError
    target = BackupTarget()
    mothers = (BackupStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "backupStateError",
        "event": "backup read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of backup read only error",
        "classDescription": "class contained all basic information/functinality of a backup read only error"
    }
