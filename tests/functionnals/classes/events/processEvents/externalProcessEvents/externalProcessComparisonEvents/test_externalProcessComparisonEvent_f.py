"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessComparisonEvents.externalProcessComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessComparisonEvent
    target = ExternalProcessTarget()
