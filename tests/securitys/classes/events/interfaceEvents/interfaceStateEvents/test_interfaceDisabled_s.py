"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceDisabled
    target = InterfaceTarget()
