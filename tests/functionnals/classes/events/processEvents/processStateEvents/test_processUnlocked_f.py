"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_processUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessUnlocked
    target = ProcessTarget()
