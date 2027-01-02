"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupError
    target = BackupTarget()
