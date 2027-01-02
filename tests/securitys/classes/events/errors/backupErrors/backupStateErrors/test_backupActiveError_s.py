"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupActiveError
    target = BackupTarget()
