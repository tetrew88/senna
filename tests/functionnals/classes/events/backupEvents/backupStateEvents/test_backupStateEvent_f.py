"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupStateEvent
    target = BackupTarget()
