"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupAccessEvents.backupChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupChecksumVerified
    target = BackupTarget()
