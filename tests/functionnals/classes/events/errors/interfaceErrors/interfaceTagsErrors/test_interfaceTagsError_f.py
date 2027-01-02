"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceTagsErrors.interfaceTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceTagsError
    target = InterfaceTarget()
