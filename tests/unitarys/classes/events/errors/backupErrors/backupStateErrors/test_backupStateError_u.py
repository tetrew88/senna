"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupStateError
    target = BackupTarget()
    mothers = (ClassStateError, BackupError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "backupStateError",
        "event": "backup state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup state error",
        "classDescription": "class contained all basic information/functinality of all backup state error of the core"
    }
