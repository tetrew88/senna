"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceCreated
    target = InterfaceTarget()
