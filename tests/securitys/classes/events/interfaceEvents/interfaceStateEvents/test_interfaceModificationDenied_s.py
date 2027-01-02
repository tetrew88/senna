"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceModificationDenied
    target = InterfaceTarget()
