"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupNotConform
    target = BackupTarget()
    mothers = (ClassNotConform, BackupError)
    defaultValues = {
        "eventType": "backupError",
        "event": "backup not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of backup not conform error",
        "classDescription": "class contained all basic information/functinality of a backup not conform error"
    }
