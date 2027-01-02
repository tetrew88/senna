"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupComparisonErrors.backupComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupComparisonError
    target = BackupTarget()
