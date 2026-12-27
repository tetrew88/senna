"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_processUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessUnlocked
    target = ProcessTarget()
