"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAccessErrors.backupAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupAccessError
    target = BackupTarget()
