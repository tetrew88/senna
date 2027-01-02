"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceTagsEvents.interfaceTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceTagRemoved
    target = InterfaceTarget()
