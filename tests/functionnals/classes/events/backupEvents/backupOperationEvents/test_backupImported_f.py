"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupOperationEvents.backupImported import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupImported_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupImported

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupImported
    target = BackupTarget()
