"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_processConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessConformityChecked
    target = ProcessTarget()
