"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessComparisonEvents.externalProcessDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessDiffChecked
    target = ExternalProcessTarget()
