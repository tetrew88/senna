"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupStateError
    target = BackupTarget()
