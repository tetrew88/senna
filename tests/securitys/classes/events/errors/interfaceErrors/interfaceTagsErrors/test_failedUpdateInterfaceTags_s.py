"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceTagsErrors.failedUpdateInterfaceTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateInterfaceTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateInterfaceTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateInterfaceTags
    target = InterfaceTarget()
