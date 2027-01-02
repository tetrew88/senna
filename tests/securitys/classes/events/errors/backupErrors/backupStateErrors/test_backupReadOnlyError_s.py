"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupReadOnlyError
    target = BackupTarget()
