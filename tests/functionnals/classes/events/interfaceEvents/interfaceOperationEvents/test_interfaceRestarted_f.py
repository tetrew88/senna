"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.interfaceRestarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceRestarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceRestarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceRestarted
    target = InterfaceTarget()
