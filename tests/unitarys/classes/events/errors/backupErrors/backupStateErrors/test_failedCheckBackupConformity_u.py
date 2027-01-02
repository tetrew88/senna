"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedCheckBackupConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBackupConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBackupConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBackupConformity
    target = BackupTarget()
    mothers = (BackupStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "backupStateError",
        "event": "failed check backup conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check backup conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check backup conformity error"
    }
