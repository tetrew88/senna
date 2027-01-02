"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceMetadataErrors.failedUpdateInterfaceIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateInterfaceIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateInterfaceIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateInterfaceIdentity
    target = InterfaceTarget()
