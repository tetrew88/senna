"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupLifeCycleEvent
    target = BackupTarget()
