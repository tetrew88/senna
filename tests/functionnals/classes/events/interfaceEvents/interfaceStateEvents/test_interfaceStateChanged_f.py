"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceStateChanged
    target = InterfaceTarget()
