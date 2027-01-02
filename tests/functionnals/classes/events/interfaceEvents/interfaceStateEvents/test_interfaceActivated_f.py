"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceActivated
    target = InterfaceTarget()
