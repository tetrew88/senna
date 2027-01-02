"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupModificationDenied
    target = BackupTarget()
