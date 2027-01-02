"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceTagsErrors.failedUpdateInterfaceTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateInterfaceTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateInterfaceTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateInterfaceTags
    target = InterfaceTarget()
