"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceExpired
    target = InterfaceTarget()
