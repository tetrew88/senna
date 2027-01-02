"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceTagsEvents.interfaceTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceTagsUpdated
    target = InterfaceTarget()
