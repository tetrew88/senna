"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceMetadataErrors.failedUpdateInterfaceSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateInterfaceSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateInterfaceSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateInterfaceSourceName
    target = InterfaceTarget()
