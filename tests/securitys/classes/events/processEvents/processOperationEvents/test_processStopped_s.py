"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_processStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessStopped
    target = ProcessTarget()
