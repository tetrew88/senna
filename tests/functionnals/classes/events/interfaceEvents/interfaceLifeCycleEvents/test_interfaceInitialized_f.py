"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceInitialized
    target = InterfaceTarget()
