"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceDisabled
    target = InterfaceTarget()
