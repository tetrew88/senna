"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceTagsEvents.interfaceTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceTagRemoved
    target = InterfaceTarget()
