"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStorageEvents.interfaceUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceUnregistered
    target = InterfaceTarget()
