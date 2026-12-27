"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_processCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessCloned
    target = ProcessTarget()
