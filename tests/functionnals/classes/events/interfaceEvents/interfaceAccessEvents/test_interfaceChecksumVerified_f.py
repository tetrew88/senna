"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceAccessEvents.interfaceChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceChecksumVerified
    target = InterfaceTarget()
