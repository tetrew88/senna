"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupEvent
    target = BackupTarget()
