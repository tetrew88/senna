"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupComparisonErrors.incompatibleBackupComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleBackupComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleBackupComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleBackupComparison
    target = BackupTarget()
