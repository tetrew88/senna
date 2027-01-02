"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceAccessEvents.interfaceInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceInspected
    target = InterfaceTarget()
