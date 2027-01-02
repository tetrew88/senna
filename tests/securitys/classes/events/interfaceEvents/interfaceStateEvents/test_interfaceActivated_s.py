"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceActivated
    target = InterfaceTarget()
