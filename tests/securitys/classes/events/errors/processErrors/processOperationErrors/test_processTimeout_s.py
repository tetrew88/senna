"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.processTimeout import *
from tests.commons.commonTargetEventTests_s import *

class Test_processTimeout_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessTimeout

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessTimeout
    target = ProcessTarget()
