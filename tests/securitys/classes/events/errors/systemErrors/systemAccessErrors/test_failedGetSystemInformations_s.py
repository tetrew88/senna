"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.failedGetSystemInformations import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSystemInformations_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSystemInformations

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSystemInformations
    target = SystemTarget()
