"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceMetadataErrors.failedUpdateInterfaceDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateInterfaceDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateInterfaceDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateInterfaceDescription
    target = InterfaceTarget()
