"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStorageEvents.interfaceSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceSaved
    target = InterfaceTarget()
