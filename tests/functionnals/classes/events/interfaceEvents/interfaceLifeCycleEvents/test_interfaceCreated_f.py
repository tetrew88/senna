"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceCreated
    target = InterfaceTarget()
