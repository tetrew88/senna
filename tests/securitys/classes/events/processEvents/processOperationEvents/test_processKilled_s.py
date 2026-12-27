"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processKilled import *
from tests.commons.commonTargetEventTests_s import *

class Test_processKilled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessKilled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessKilled
    target = ProcessTarget()
