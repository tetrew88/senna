"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStorageEvents.interfaceLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceLoaded
    target = InterfaceTarget()
