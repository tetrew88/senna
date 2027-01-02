"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupActiveError
    target = BackupTarget()
