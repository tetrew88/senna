"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.interfaceOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceOperationEvent
    target = InterfaceTarget()
