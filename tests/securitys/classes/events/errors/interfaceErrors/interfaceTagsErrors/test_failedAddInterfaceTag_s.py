"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceTagsErrors.failedAddInterfaceTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddInterfaceTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddInterfaceTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddInterfaceTag
    target = InterfaceTarget()
