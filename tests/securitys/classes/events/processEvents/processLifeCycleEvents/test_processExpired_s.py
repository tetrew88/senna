"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_processExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessExpired
    target = ProcessTarget()
