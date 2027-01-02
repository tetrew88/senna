"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupOperationEvents.backupRestored import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupRestored_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupRestored

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupRestored
    target = BackupTarget()
