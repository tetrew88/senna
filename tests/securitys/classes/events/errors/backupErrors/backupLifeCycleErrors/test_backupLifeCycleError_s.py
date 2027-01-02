"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.backupLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupLifeCycleError
    target = BackupTarget()
