"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.backupLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupLifeCycleError
    target = BackupTarget()
