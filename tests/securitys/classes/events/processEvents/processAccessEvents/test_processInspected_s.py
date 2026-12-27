"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processAccessEvents.processInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_processInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessInspected
    target = ProcessTarget()
