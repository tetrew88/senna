"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_processConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessConformityChecked
    target = ProcessTarget()
