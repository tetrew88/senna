"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAccessErrors.failedInspectBackup import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectBackup_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectBackup

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectBackup
    target = BackupTarget()
    mothers = (BackupAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "backupAccessError",
        "event": "failed inspect backup",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect backup error",
        "classDescription": "class contained all basic information/functinality of a failed inspect backup error"
    }
