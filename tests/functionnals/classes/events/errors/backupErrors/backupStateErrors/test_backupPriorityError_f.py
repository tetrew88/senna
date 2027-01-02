"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupPriorityError
    target = BackupTarget()
