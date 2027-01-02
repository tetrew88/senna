"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.backupLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupLifeCycleError
    target = BackupTarget()
    mothers = (ClassLifeCycleError, BackupError)
    defaultValues = {
        "eventType": "backupLifeCycleError",
        "event": "backup life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of backup life cycle error",
        "classDescription": "class contained all basic information/functinality of all backup life cycle error of the core"
    }
