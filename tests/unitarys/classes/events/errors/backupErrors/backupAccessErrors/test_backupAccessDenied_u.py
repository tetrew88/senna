"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAccessErrors.backupAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupAccessDenied
    target = BackupTarget()
    mothers = (BackupAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "backupAccessError",
        "event": "backup access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of backup access denied error",
        "classDescription": "class contained all basic information/functinality of a backup access denied error"
    }
