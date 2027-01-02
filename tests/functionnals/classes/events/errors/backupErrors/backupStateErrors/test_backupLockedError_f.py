"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupLockedError
    target = BackupTarget()
