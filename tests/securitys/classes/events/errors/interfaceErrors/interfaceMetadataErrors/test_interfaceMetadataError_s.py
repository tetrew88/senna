"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceMetadataErrors.interfaceMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceMetadataError
    target = InterfaceTarget()
