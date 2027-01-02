"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceMetadataErrors.failedUpdateInterfaceSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateInterfaceSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateInterfaceSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateInterfaceSourceName
    target = InterfaceTarget()
