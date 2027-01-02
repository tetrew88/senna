"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceMetadataErrors.interfaceMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceMetadataError
    target = InterfaceTarget()
