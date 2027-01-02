"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceTagsEvents.interfaceTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceTagAdded
    target = InterfaceTarget()
