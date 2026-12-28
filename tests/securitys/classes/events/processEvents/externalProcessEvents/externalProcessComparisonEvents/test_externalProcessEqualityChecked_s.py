"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessComparisonEvents.externalProcessEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessEqualityChecked
    target = ExternalProcessTarget()
