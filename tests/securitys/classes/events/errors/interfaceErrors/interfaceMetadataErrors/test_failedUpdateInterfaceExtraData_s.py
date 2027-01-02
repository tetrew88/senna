"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceMetadataErrors.failedUpdateInterfaceExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateInterfaceExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateInterfaceExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateInterfaceExtraData
    target = InterfaceTarget()
