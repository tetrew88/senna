"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupReadOnlyError
    target = BackupTarget()
