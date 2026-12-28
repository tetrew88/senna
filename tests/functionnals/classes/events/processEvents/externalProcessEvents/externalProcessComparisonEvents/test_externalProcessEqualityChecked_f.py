"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessComparisonEvents.externalProcessEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessEqualityChecked
    target = ExternalProcessTarget()
