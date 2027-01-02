"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupStateError
    target = BackupTarget()
