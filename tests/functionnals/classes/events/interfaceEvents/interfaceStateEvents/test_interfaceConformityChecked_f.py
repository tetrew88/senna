"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceConformityChecked
    target = InterfaceTarget()
