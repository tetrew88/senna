"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemInitialized
    target = SystemTarget()
