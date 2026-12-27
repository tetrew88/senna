"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_processInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessInitialized
    target = ProcessTarget()
