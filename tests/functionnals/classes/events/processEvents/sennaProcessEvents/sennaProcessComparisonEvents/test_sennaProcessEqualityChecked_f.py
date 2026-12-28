"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessComparisonEvents.sennaProcessEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessEqualityChecked
    target = SennaProcessTarget()
