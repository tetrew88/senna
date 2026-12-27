"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processSuspended import *
from tests.commons.commonTargetEventTests_s import *

class Test_processSuspended_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessSuspended

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessSuspended
    target = ProcessTarget()
