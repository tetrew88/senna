"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAccessErrors.backupAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupAccessError
    target = BackupTarget()
    mothers = (ClassAccessError, BackupError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "backupAccessError",
        "event": "backup access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of backup access error",
        "classDescription": "class contained all basic information/functinality of all backup access error of the core"
    }
