"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessComparisonEvents.externalProcessComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessComparisonEvent
    target = ExternalProcessTarget()
