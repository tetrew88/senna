"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processCrashed import *
from tests.commons.commonTargetEventTests_s import *

class Test_processCrashed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessCrashed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessCrashed
    target = ProcessTarget()
