"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceTagsErrors.failedRemoveInterfaceTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveInterfaceTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveInterfaceTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveInterfaceTag
    target = InterfaceTarget()
