"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.interfaceRestarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceRestarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceRestarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceRestarted
    target = InterfaceTarget()
