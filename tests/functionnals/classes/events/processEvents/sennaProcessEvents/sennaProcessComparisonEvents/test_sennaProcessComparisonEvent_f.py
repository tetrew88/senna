"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessComparisonEvents.sennaProcessComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessComparisonEvent
    target = SennaProcessTarget()
