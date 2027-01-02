"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.interfaceClosed import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceClosed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceClosed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceClosed
    target = InterfaceTarget()
