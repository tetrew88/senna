"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupInactiveError
    target = BackupTarget()
