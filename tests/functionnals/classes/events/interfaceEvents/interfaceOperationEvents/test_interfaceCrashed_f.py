"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.interfaceCrashed import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceCrashed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceCrashed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceCrashed
    target = InterfaceTarget()
