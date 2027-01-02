"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.interfaceOpened import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceOpened_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceOpened

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceOpened
    target = InterfaceTarget()
