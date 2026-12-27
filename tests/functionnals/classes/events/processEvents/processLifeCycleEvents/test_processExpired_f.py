"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_processExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessExpired
    target = ProcessTarget()
