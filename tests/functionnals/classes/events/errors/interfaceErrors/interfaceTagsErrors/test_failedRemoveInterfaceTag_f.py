"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceTagsErrors.failedRemoveInterfaceTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveInterfaceTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveInterfaceTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveInterfaceTag
    target = InterfaceTarget()
