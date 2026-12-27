"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_processPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessPriorityChanged
    target = ProcessTarget()
