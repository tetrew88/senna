"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processResumed import *
from tests.commons.commonTargetEventTests_s import *

class Test_processResumed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessResumed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessResumed
    target = ProcessTarget()
