"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStorageEvents.interfaceRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceRegistered
    target = InterfaceTarget()
