"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStorageEvents.interfaceRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceRegistered
    target = InterfaceTarget()
