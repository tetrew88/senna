"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupError
    target = BackupTarget()
    mothers = (BackupEvent, ClassError)
    defaultValues = {
        "eventType": "backupError",
        "event": "backup error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup error",
        "classDescription": "class contained all basic information/functinality of all backup error of the core"
    }
