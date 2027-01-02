"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceAccessEvents.interfaceChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceChecksumVerified
    target = InterfaceTarget()
