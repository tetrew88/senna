"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceUpdated
    target = InterfaceTarget()
