"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.interfaceOpened import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceOpened_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceOpened

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceOpened
    target = InterfaceTarget()
