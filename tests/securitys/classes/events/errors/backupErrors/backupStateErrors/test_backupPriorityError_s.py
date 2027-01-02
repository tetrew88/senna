"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupPriorityError
    target = BackupTarget()
