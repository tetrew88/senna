"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceTagsEvents.interfaceTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceTagsUpdated
    target = InterfaceTarget()
