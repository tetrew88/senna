"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.backupExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupExpiredError
    target = BackupTarget()
