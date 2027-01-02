"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupError import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupError
    target = BackupTarget()
