"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceTagsErrors.interfaceTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceTagsError
    target = InterfaceTarget()
