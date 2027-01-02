"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAccessErrors.backupAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupAccessError
    target = BackupTarget()
