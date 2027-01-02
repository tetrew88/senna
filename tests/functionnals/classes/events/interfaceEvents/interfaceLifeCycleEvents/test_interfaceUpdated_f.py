"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceUpdated
    target = InterfaceTarget()
