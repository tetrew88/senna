"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStorageEvents.interfaceLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceLoaded
    target = InterfaceTarget()
