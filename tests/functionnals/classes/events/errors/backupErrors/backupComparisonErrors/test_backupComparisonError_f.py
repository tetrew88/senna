"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupComparisonErrors.backupComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupComparisonError
    target = BackupTarget()
