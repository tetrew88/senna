"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_processInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessInitialized
    target = ProcessTarget()
