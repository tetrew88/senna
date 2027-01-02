"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceMetadataErrors.failedUpdateInterfaceDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateInterfaceDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateInterfaceDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateInterfaceDescription
    target = InterfaceTarget()
