"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceMetadataErrors.failedUpdateInterfaceExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateInterfaceExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateInterfaceExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateInterfaceExtraData
    target = InterfaceTarget()
