"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStorageEvents.interfaceUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceUnregistered
    target = InterfaceTarget()
