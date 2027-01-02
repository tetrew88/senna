"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedCheckBackupConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBackupConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBackupConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBackupConformity
    target = BackupTarget()
