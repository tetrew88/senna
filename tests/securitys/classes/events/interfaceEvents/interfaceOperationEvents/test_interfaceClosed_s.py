"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.interfaceClosed import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceClosed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceClosed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceClosed
    target = InterfaceTarget()
