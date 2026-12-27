"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_processLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessLocked
    target = ProcessTarget()
