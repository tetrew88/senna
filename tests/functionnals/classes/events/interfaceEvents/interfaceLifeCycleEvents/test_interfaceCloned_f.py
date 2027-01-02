"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceCloned
    target = InterfaceTarget()
