"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_processCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessCloned
    target = ProcessTarget()
